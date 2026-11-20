import asyncio
import logging

from scheduling.event import Events
from scheduling.runqueue import Runqueue, Runqueues
from scheduling.task import Task

logger = logging.getLogger(__name__)


class Scheduler:
    def __init__(self, runqueues: Runqueues):
        self.rqs = runqueues
        self._logger = logging.getLogger(__name__)
        # self._wait_event = asyncio.Event()
        self._wait_events = Events({key: asyncio.Event() for key in runqueues})

    def _pick_next_task(self, rq: Runqueue) -> Task:
        # TODO: Instead of poping, can run a selection
        # algorithm.
        task = rq.retrieve()
        return task

    def _sleep_worker(self, id: int, events: Events) -> None:
        event_handler = events.get_by_worker_id(id=id)
        event_handler.clear()

    def run(self, worker_id: int) -> Task:
        """
        Runs scheduling/selection algorithm on the runqueues.
        """
        logger.debug("Scheduler started.")
        worker_rq: Runqueue | None = self.rqs.get_by_id(worker_id=worker_id)
        match worker_rq:
            case None:
                self._logger.error("Worker runqueue not found.")
                raise SystemExit
            case _:
                task = self._pick_next_task(rq=worker_rq)
                if task.is_idle():
                    self._sleep_worker(id=worker_id, events=self._wait_events)

                logger.debug("Scheduler ended.")
                return task

    def _choose_task_runqueue(self, rqs: Runqueues) -> int:
        selected_rq = min(rqs.values(), key=lambda rq: rq.get_current_size())
        return selected_rq.get_worker_id()

    def _wake_worker(self, id: int, events: Events) -> None:
        event_handler = events.get_by_worker_id(id=id)
        event_handler.set()

    async def enqueue_task(self, task: Task, rqs: Runqueues) -> None:
        worker_id: int = self._choose_task_runqueue(rqs=rqs)
        selected_rq = rqs.get(worker_id)
        match selected_rq:
            case None:
                # TODO: Maybe abord the program?
                self._logger.error("Selected runqueue not found.")
                raise SystemExit
            case _:
                prev_task: Task = selected_rq.retrieve()
                selected_rq.add(task=task)
                # Check if worker was idle and wake it.
                if prev_task.is_idle():
                    self._wake_worker(id=worker_id, events=self._wait_events)

    async def wait_on_event(self, worker_id: int) -> None:
        event_handler = self._wait_events.get_by_worker_id(id=worker_id)
        await event_handler.wait()
