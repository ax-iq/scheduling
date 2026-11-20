import logging

from scheduling.config import WorkerInventory
from scheduling.scheduler import Scheduler
from scheduling.task import Task


class Worker:
    def __init__(self, scheduler: Scheduler, id: int) -> None:
        self._logger = logging.getLogger(__name__)
        self._id = id
        self._scheduler = scheduler

    async def run(self) -> None:
        while True:
            self._logger.debug(f"Worker[{self._id}] Running.")

            # Get new task for work.
            task: Task = self._scheduler.run(self._id)

            # Sleep on idle task and wait for scheduler notification.
            await self._scheduler.wait_on_event(worker_id=self._id)

            # TODO: Do work.
            self._logger.debug(f"Working on tast[{task.get_id()}]")

    def get_id(self) -> int:
        return self._id

    @classmethod
    def make_workers(
        cls, inventory: WorkerInventory, scheduler: Scheduler
    ) -> list[Worker]:
        return [
            Worker(scheduler=scheduler, id=worker_cfg["id"]) for worker_cfg in inventory
        ]
