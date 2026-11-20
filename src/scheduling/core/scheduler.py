import asyncio
import logging

from scheduling.core.config import WorkerInventory
from scheduling.core.event import Events
from scheduling.core.runqueue import Runqueue, Runqueues
from scheduling.core.task import Task

logger = logging.getLogger(__name__)

# TODO: Make the scheduler own the runqueues.
# - Update __init__
# - Update enqueue_task


class Scheduler:
    def __init__(self, worker_inventory: WorkerInventory):
        rqs = Runqueues(
            {item["id"]: Runqueue(worker_id=item["id"]) for item in worker_inventory}
        )
        self._rqs = rqs
        self._logger = logging.getLogger(__name__)
        # self._wait_event = asyncio.Event()
        self._wait_events = Events({key: asyncio.Event() for key in rqs})

    def _pick_next_task(self, rq: Runqueue) -> Task:
        # TODO: Instead of poping, can run a selection
        # algorithm.
        task = rq.retrieve_task()
        return task

    def _sleep_worker(self, id: int, events: Events) -> None:
        event_handler = events.get_by_worker_id(id=id)
        event_handler.clear()

    def run(self, worker_id: int) -> Task:
        """
        Runs scheduling/selection algorithm on the runqueues.
        """
        logger.debug(f"Scheduling started for Worker[{worker_id}].")
        worker_rq: Runqueue = self._rqs.get_by_id(worker_id=worker_id)
        task = self._pick_next_task(rq=worker_rq)
        if task.is_idle():
            self._sleep_worker(id=worker_id, events=self._wait_events)
        logger.debug(f"Scheduling ended for Worker[{worker_id}].")
        return task

    def _choose_task_runqueue(self, rqs: Runqueues) -> int:
        selected_rq = min(rqs.values(), key=lambda rq: rq.get_current_size())
        return selected_rq.get_worker_id()

    def _wake_worker(self, id: int, events: Events) -> None:
        event_handler = events.get_by_worker_id(id=id)
        event_handler.set()

    async def enqueue_task(self, task: Task) -> None:
        worker_id: int = self._choose_task_runqueue(rqs=self._rqs)
        selected_rq = self._rqs.get_by_id(worker_id=worker_id)

        prev_task: Task = selected_rq.peak()
        selected_rq.add(task=task)
        # Check if worker was idle and wake it.
        if prev_task.is_idle():
            self._wake_worker(id=worker_id, events=self._wait_events)

    async def wait_on_event(self, worker_id: int) -> None:
        event_handler = self._wait_events.get_by_worker_id(id=worker_id)
        await event_handler.wait()
