import logging

from scheduling.runqueue import Runqueue
from scheduling.scheduler import Scheduler


class Worker:
    def __init__(self, scheduler: Scheduler, runqueue: Runqueue) -> None:
        self._scheduler = scheduler
        self._runqueue = runqueue
        self._logger = logging.getLogger(__name__)

    async def run(self) -> None:
        while True:
            self._logger.debug("Worker Running.")
            # TODO: stop worker only on user signal

            await self._scheduler.run()
            task = await self._runqueue.get()  # TODO
            # TODO: Do some work using task.
            self._logger.debug(f"Working on the tast: {task}")
