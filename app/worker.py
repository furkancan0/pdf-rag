import asyncio
from arq import Retry
from arq.connections import RedisSettings
from sqlalchemy import update
from .core import REDIS_URL, Document, Session, init_db
from .ingest import index_document

MAX_TRIES = 4

async def set_status(doc_id, **values):
    async with Session.begin() as s:
        await s.execute(update(Document).where(Document.id == doc_id).values(**values))

async def ingest(ctx, doc_id: int):
    attempt = ctx["job_try"]
    await set_status(doc_id, status="processing", attempts=attempt)
    try:
        await asyncio.wait_for(index_document(doc_id), timeout=3500)
    except Exception as e:
        final = attempt >= MAX_TRIES
        await set_status(doc_id, status="failed" if final else "retrying", error=repr(e)[:1000], stage="failed" if final else "waiting to retry")
        if final:
            raise
        raise Retry(defer=15 * 2 ** (attempt - 1))  # 15s, 30s, 60s

async def startup(ctx):
    await init_db()

class WorkerSettings:
    functions = [ingest]
    redis_settings = RedisSettings.from_dsn(REDIS_URL)
    on_startup = startup
    max_tries = MAX_TRIES
    job_timeout = 3600
    max_jobs = 1
    keep_result = 0  # lets a failed document be queued again under the same job id
