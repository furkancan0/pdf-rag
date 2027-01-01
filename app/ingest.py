import asyncio, base64, io, json
from functools import lru_cache
from pathlib import Path
from docling.chunking import HybridChunker
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions, TesseractCliOcrOptions
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling_core.transforms.chunker.tokenizer.huggingface import HuggingFaceTokenizer
from docling_core.types.doc import PictureItem, TableItem
from sqlalchemy import delete
from transformers import AutoTokenizer
from .files import remove_unused, save_by_content
from .core import CHUNK_TOKENS, DATA, TOKENIZER, index_config, Chunk, Document, Image, Session, chat, embed

@lru_cache
def tools():
    o = PdfPipelineOptions()
    o.do_ocr, o.do_table_structure, o.generate_picture_images, o.images_scale = True, True, True, 2.0
    o.ocr_options = TesseractCliOcrOptions(lang=["eng"])
    converter = DocumentConverter(format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=o)})
    tok = HuggingFaceTokenizer(tokenizer=AutoTokenizer.from_pretrained(TOKENIZER), max_tokens=CHUNK_TOKENS)
    return converter, HybridChunker(tokenizer=tok, merge_peers=True)

def box(doc, p):
    size = doc.pages[p.page_no].size
    b = p.bbox.to_top_left_origin(page_height=size.height)
    return {"page": p.page_no, "x0": b.l / size.width, "y0": b.t / size.height, "x1": b.r / size.width, "y1": b.b / size.height}

async def progress(doc_id, stage, pct):
    async with Session.begin() as s:
        d = await s.get(Document, doc_id)
        d.stage, d.progress = stage, pct

def parse(doc_id: int):
    converter, chunker = tools()
    doc = converter.convert(f"{DATA}/pdfs/{doc_id}.pdf").document
    order = {item.self_ref: i for i, (item, _) in enumerate(doc.iterate_items(traverse_pictures=True))}
    chunks = []
    for c in chunker.chunk(dl_doc=doc):
        items = c.meta.doc_items
        chunks.append({
            "content": chunker.contextualize(chunk=c),
            "pages": sorted({p.page_no for i in items for p in i.prov}),
            "tables": [i.export_to_html(doc=doc) for i in items if isinstance(i, TableItem)],
            "pos": [order[i.self_ref] for i in items if i.self_ref in order],
            "images": [],
            "headings": c.meta.headings or [],
            "boxes": [box(doc, p) for i in items for p in i.prov],
        })
    folder = Path(DATA, "images", str(doc_id))
    folder.mkdir(parents=True, exist_ok=True)  # old images stay until the new rows are committed
    pictures = []
    for pic in (p for p in doc.pictures if isinstance(p, PictureItem)):
        img = pic.get_image(doc)
        if img is None or min(img.size) < 80:  # skip icons and rules
            continue
        buffer = io.BytesIO()
        img.save(buffer, format="PNG")
        name = save_by_content(folder, buffer.getvalue())
        pictures.append({"path": f"{doc_id}/{name}", "page": pic.prov[0].page_no if pic.prov else 0,
                         "pos": order.get(pic.self_ref, 0), "caption": pic.caption_text(doc), "bbox": box(doc, pic.prov[0]) if pic.prov else None})
    return chunks, pictures

def link(chunks, pic):
    """Same page first, then nearest in reading order, favouring the text before the image."""
    def distance(c):
        gap = min((pic["pos"] - p if p <= pic["pos"] else (p - pic["pos"]) * 1.5 for p in c["pos"]), default=1e9)
        return (pic["page"] not in c["pages"], gap)
    return min(chunks, key=distance) if chunks else None

async def index_document(doc_id: int):
    await progress(doc_id, "parsing", 10)
    chunks, pictures = await asyncio.to_thread(parse, doc_id)
    for n, pic in enumerate(pictures):
        await progress(doc_id, f"describing image {n + 1} of {len(pictures)}", 30 + 50 * n // len(pictures))
        b64 = base64.b64encode(Path(DATA, "images", pic["path"]).read_bytes()).decode()
        # The caption is added afterwards: given in the prompt, the model tends to just repeat it.
        seen = await chat(
            "Describe what is visible in this image. Copy every readable label, heading and number exactly. "
            "Say which items are grouped together and how boxes or arrows connect. Do not guess.",
            [b64], {"num_predict": 500, "repeat_penalty": 1.1})
        pic["description"] = f"{seen}\nCaption: {pic['caption']}" if pic["caption"] else seen
        target = link(chunks, pic)
        if target is None:
            target = {"content": pic["description"], "pages": [pic["page"]], "tables": [], "headings": [], "boxes": [pic["bbox"]] if pic["bbox"] else [], "pos": [pic["pos"]], "images": []}
            chunks.append(target)
        target["images"].append(pic)
    if not chunks:
        raise ValueError("No content extracted from PDF")
    for c in chunks:
        c["search_text"] = "\n".join([c["content"]] + [f"Image: {p['description']}" for p in c["images"]])
    await progress(doc_id, "embedding", 85)
    vectors = await embed([c["search_text"] for c in chunks])
    async with Session.begin() as s:  # atomic replace
        await s.execute(delete(Chunk).where(Chunk.document_id == doc_id))
        for c, v in zip(chunks, vectors):
            row = Chunk(document_id=doc_id, embedding=v, **{k: c[k] for k in ("content", "search_text", "pages", "tables", "headings", "boxes")})
            s.add(row)
            await s.flush()
            s.add_all(Image(chunk_id=row.id, **{k: p[k] for k in ("path", "description", "page", "bbox")}) for p in c["images"])
        doc = await s.get(Document, doc_id)
        doc.status, doc.error, doc.stage, doc.progress = "indexed", None, "done", 100
    # committed: nothing references the other files any more
    remove_unused(Path(DATA, "images", str(doc_id)), {Path(p["path"]).name for p in pictures})
    Path(DATA, f"index-{doc_id}.json").write_text(json.dumps(index_config()))