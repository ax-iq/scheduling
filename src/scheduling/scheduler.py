import logging

from scheduling.runqueue import Runqueues
from scheduling.task import Backlog, Task

logger = logging.getLogger(__name__)


class Scheduler:
    def __init__(self, backlog: Backlog, runqueues: Runqueues):
        self._backlog: Backlog = backlog
        self._runqueues = runqueues
        self._logger = logging.getLogger(__name__)

    # def add_to_backlog(self, task: Task) -> None:
    #     self._backlog.appendleft(task)

    async def run(self):
        """
        Runs scheduling/selection algorithm on the backlog
        of tasks and push the selected Task to the runqueue.
        """
        logger.debug("Scheduler started.")
        try:
            task = self._schedule(backlog=self._backlog)
            # TODO: Push to the selected worker runqueue.
            # That suppose that self._schedule returns (task, runqueue).
            await self._runqueues[0].put(task)
        except IndexError:
            self._logger.info(msg="There is no task to schedule.")
        logger.debug("Scheduler ended.")

    def _schedule(self, backlog: Backlog) -> Task:
        # TODO: Instead of poping, can run a selection
        # algorithm.
        task = backlog.pop()
        return task
