import hashlib, os
from pathlib import Path
import httpx
from pgvector.sqlalchemy import Vector
from sqlalchemy import Computed, ForeignKey, Index, text
from sqlalchemy.dialects.postgresql import JSONB, TSVECTOR
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

DATA = "/data"
LLM = os.getenv("LLM_MODEL", "qwen2.5vl:3b")
ANSWER_MODEL = os.getenv("ANSWER_MODEL") or LLM
EMBED = os.getenv("EMBED_MODEL", "nomic-embed-text")
OLLAMA = os.getenv("OLLAMA_BASE_URL", "http://ollama:11434")
REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379")
EMBED_DIM = int(os.getenv("EMBED_DIM", "768"))
CHUNK_TOKENS = int(os.getenv("CHUNK_TOKENS", "512"))
TOKENIZER = os.getenv("TOKENIZER", "nomic-ai/nomic-embed-text-v1.5")

def file_hash(name):
    return hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()[:8]

def index_config():
    return {"embed_model": EMBED, "embed_dim": EMBED_DIM, "chunk_tokens": CHUNK_TOKENS,
            "tokenizer": TOKENIZER, "vision_model": LLM, "ingest_code": file_hash("ingest.py")}

engine = create_async_engine(os.environ["DATABASE_URL"], pool_pre_ping=True)
Session = async_sessionmaker(engine, expire_on_commit=False)

class Base(DeclarativeBase): pass

class Document(Base):
    __tablename__ = "documents"
    id: Mapped[int] = mapped_column(primary_key=True)
    sha256: Mapped[str] = mapped_column(unique=True)
    filename: Mapped[str]
    status: Mapped[str] = mapped_column(default="queued")  # queued|processing|retrying|indexed|failed
    attempts: Mapped[int] = mapped_column(default=0)
    error: Mapped[str | None]
    stage: Mapped[str] = mapped_column(default="queued", server_default="queued")
    progress: Mapped[int] = mapped_column(default=0, server_default="0")

class Chunk(Base):
    __tablename__ = "chunks"
    id: Mapped[int] = mapped_column(primary_key=True)
    document_id: Mapped[int] = mapped_column(ForeignKey("documents.id", ondelete="CASCADE"), index=True)
    content: Mapped[str]
    search_text: Mapped[str]  # content + linked image descriptions
    pages: Mapped[list] = mapped_column(JSONB)
    tables: Mapped[list] = mapped_column(JSONB)  # HTML strings
    headings: Mapped[list] = mapped_column(JSONB, default=list, server_default="[]")
    boxes: Mapped[list] = mapped_column(JSONB, default=list, server_default="[]")  # page + 0..1, top-left origin
    embedding = mapped_column(Vector(EMBED_DIM), nullable=False)
    tsv = mapped_column(TSVECTOR, Computed("to_tsvector('english', search_text)", persisted=True))
    __table_args__ = (
        Index("ix_tsv", "tsv", postgresql_using="gin"),
        Index("ix_vec", "embedding", postgresql_using="hnsw", postgresql_ops={"embedding": "vector_cosine_ops"}),
    )

class Image(Base):
    __tablename__ = "images"
    id: Mapped[int] = mapped_column(primary_key=True)
    chunk_id: Mapped[int] = mapped_column(ForeignKey("chunks.id", ondelete="CASCADE"), index=True)
    path: Mapped[str]  # relative to DATA/images; becomes the S3 key later
    description: Mapped[str]
    page: Mapped[int]
    bbox: Mapped[dict | None] = mapped_column(JSONB)

class Conversation(Base):
    __tablename__ = "conversations"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    document_id: Mapped[int | None]
    messages: Mapped[list] = mapped_column(JSONB)

async def init_db():
    async with engine.begin() as c:
        await c.execute(text("SELECT pg_advisory_xact_lock(1)"))
        await c.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
        await c.run_sync(Base.metadata.create_all)
        for t, col in (("documents", "stage text NOT NULL DEFAULT 'queued'"), ("documents", "progress int NOT NULL DEFAULT 0"),
                       ("chunks", "headings jsonb NOT NULL DEFAULT '[]'"), ("chunks", "boxes jsonb NOT NULL DEFAULT '[]'"),
                       ("images", "bbox jsonb")):  # upgrade databases from the earlier version
            await c.execute(text(f"ALTER TABLE {t} ADD COLUMN IF NOT EXISTS {col}"))

async def ollama(path: str, payload: dict) -> dict:
    async with httpx.AsyncClient(base_url=OLLAMA, timeout=600) as client:
        r = await client.post(path, json=payload)
        if r.is_error:  # keep Ollama's own explanation in the logs
            raise httpx.HTTPStatusError(f"Ollama {r.status_code}: {r.text[:500]}", request=r.request, response=r)
        return r.json()

async def embed(texts: list[str], kind: str = "search_document") -> list:
    out = []
    for i in range(0, len(texts), 16):
        batch = [f"{kind}: {t}" if "nomic" in EMBED else t for t in texts[i:i + 16]]
        out += (await ollama("/api/embed", {"model": EMBED, "input": batch}))["embeddings"]
    return out

async def chat(prompt: str, images: list[str] = [], options: dict = {}, model: str = LLM) -> str:
    r = await ollama("/api/chat", {"model": model, "stream": False,
        "options": {"temperature": 0, "seed": 42, "num_ctx": 8192, **options},
        "messages": [{"role": "user", "content": prompt, "images": images}]})
    return r["message"]["content"].strip()