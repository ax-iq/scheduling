import asyncio
import logging
import typing

from scheduling.config import WorkerInventory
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
    inventory = WorkerInventory(({"id": WORKER_ID},))

    scheduler = Scheduler(worker_inventory=inventory)
    worker = Worker(scheduler=scheduler, id=inventory[0]["id"])

    # TODO Get the task from user/other service.
    task = Task(idle=False, id=1)
    await scheduler.enqueue_task(task=task)

    await asyncio.gather(worker.run())
