import asyncio
import logging
from asyncio import Queue

from scheduling.runqueue import Runqueues
from scheduling.scheduler import Scheduler
from scheduling.task import Backlog, Task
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

    backlog = Backlog()
    rqs = Runqueues({0: Queue()})

    scheduler = Scheduler(backlog=backlog, runqueues=rqs)

    task = Task()  # TODO Get the task from user/other service.
    backlog.add(task=task)

    worker = Worker(scheduler=scheduler, runqueue=rqs[0])

    await asyncio.gather(worker.run())
