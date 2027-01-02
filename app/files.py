"""File handling that stays safe when a database transaction or an indexing run fails."""
import hashlib, os, shutil, uuid
from pathlib import Path

def write_atomic(path: Path, data: bytes) -> None:
    """Readers see the old file or the complete new one, never a partial write."""
    if path.exists() and path.read_bytes() == data:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.{uuid.uuid4().hex}.tmp")
    try:
        tmp.write_bytes(data)
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)

def save_by_content(folder: Path, data: bytes, suffix: str = ".png") -> str:
    """Named after its content, so a new run never overwrites a different file."""
    name = hashlib.sha256(data).hexdigest()[:20] + suffix
    write_atomic(folder / name, data)
    return name

def remove_unused(folder: Path, keep: set[str]) -> None:
    """Call only after the database commit that stopped referencing the other files."""
    for f in folder.glob("*"):
        if f.is_file() and f.name not in keep:
            f.unlink(missing_ok=True)

def remove_document_files(root: Path, doc_id: int) -> None:
    (root / "pdfs" / f"{doc_id}.pdf").unlink(missing_ok=True)
    (root / f"index-{doc_id}.json").unlink(missing_ok=True)
    shutil.rmtree(root / "images" / str(doc_id), ignore_errors=True)
