import asyncio
import logging

from scheduling.core.config import WorkerInventory
from scheduling.core.scheduler import Scheduler
from scheduling.core.task import Task


class Worker:
    def __init__(self, scheduler: Scheduler, id: int) -> None:
        self._logger = logging.getLogger(__name__)
        self._id = id
        self._scheduler = scheduler

    async def run(self) -> None:
        self._logger.debug(f"Worker[{self._id}] Started.")
        while True:
            # Get new task for work.
            task: Task = self._scheduler.run(self._id)

            if task.is_idle():
                self._logger.debug(f"Worker[{self._id}] put to sleep.")

            # Sleep on idle task and wait for scheduler notification.
            await self._scheduler.wait_on_event(worker_id=self._id)

            # TODO: Do work.
            if task.is_idle():
                self._logger.debug(f"Worker[{self._id}] waking up from sleep.")
            else:
                self._logger.debug(
                    f"Worker[{self._id}] is working on tast[{task.get_id()}]"
                )

            await asyncio.sleep(delay=15)  # TODO: Remove because work simulation.

    def get_id(self) -> int:
        return self._id

    @classmethod
    def make_workers(
        cls, inventory: WorkerInventory, scheduler: Scheduler
    ) -> list[Worker]:
        return [
            Worker(scheduler=scheduler, id=worker_cfg["id"]) for worker_cfg in inventory
        ]
