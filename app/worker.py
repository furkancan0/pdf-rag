import asyncio
from arq import Retry, cron
from arq.jobs import Job, JobStatus
from arq.connections import RedisSettings
from sqlalchemy import select, update
from .core import REDIS_URL, Document, Session, init_db
from .ingest import index_document

MAX_TRIES = 4

async def set_status(doc_id, **values):
    async with Session.begin() as s:
        return (await s.execute(update(Document).where(Document.id == doc_id).values(**values))).rowcount

async def ingest(ctx, doc_id: int):
    attempt = ctx["job_try"]
    if not await set_status(doc_id, status="processing", attempts=attempt):
        return  # deleted while the job was waiting
    try:
        await asyncio.wait_for(index_document(doc_id), timeout=3500)
    except Exception as e:
        final = attempt >= MAX_TRIES
        await set_status(doc_id, status="failed" if final else "retrying", error=repr(e)[:1000], stage="failed" if final else "waiting to retry")
        if final:
            raise
        raise Retry(defer=15 * 2 ** (attempt - 1))  # 15s, 30s, 60s

async def requeue_stuck(ctx):
    """Recovers documents whose job was lost, for example when Redis was down during an upload."""
    async with Session.begin() as s:
        unfinished = select(Document).where(Document.status.in_(["queued", "processing", "retrying"]))
        for doc in await s.scalars(unfinished.with_for_update(skip_locked=True)):
            job_id = f"ingest:{doc.id}"
            if doc.attempts < MAX_TRIES:
                await ctx["redis"].enqueue_job("ingest", doc.id, _job_id=job_id)  # ignored if it exists
            elif await Job(job_id, ctx["redis"]).status() == JobStatus.not_found:
                doc.status, doc.stage, doc.error = "failed", "failed", "Indexing stopped after repeated attempts"

async def startup(ctx):
    await init_db()

class WorkerSettings:
    functions = [ingest]
    redis_settings = RedisSettings.from_dsn(REDIS_URL)
    on_startup = startup
    cron_jobs = [cron(requeue_stuck, minute=set(range(0, 60, 5)), run_at_startup=True)]
    max_tries = MAX_TRIES
    job_timeout = 3600
    max_jobs = 1
    keep_result = 0  # lets a failed document be queued again under the same job id
