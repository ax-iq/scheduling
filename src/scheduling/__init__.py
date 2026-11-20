import asyncio
import logging

from scheduling.config import WorkerInventory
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

    inventory = WorkerInventory(({"id": 0}, {"id": 1}, {"id": 2}))

    scheduler = Scheduler(worker_inventory=inventory)
    workers = Worker.make_workers(inventory=inventory, scheduler=scheduler)

    # TODO Get the task from user/other service.
    task = Task(idle=False, id=1)
    await scheduler.enqueue_task(task=task)

    # await asyncio.gather(worker.run())
    await asyncio.gather(*[worker.run() for worker in workers])
