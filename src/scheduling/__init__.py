import asyncio
import logging

from scheduling.runqueue import Runqueue, Runqueues
from scheduling.scheduler import Scheduler
from scheduling.task import Task
from scheduling.worker import Worker

# WORKER_NB = 3 # TODO

_logger = logging.getLogger(__name__)


def main() -> None:
    try:
        asyncio.run(_run())
    except KeyboardInterrupt:
        _logger.info("App ended.")


async def _run() -> None:
    logging.basicConfig(level="DEBUG")
    logger = logging.getLogger(__name__)
    logger.info("App started.")

    WORKER_ID: int = 0
    rqs = Runqueues({WORKER_ID: Runqueue(worker_id=WORKER_ID)})

    scheduler = Scheduler(runqueues=rqs)

    worker = Worker(scheduler=scheduler, id=WORKER_ID)

    task = Task(idle=False, id=1)  # TODO Get the task from user/other service.
    await scheduler.enqueue_task(task=task, rqs=rqs)

    await asyncio.gather(worker.run())
