import logging
from collections import deque

from scheduling.task import Task


class Runqueue(deque[Task]):
    def __init__(self, *args, worker_id: int, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self._worker_id = worker_id
        self._current_size = 1
        self._logger = logging.getLogger(__name__)
        self.append(Task(idle=True, id=0))

    def add(self, task: Task) -> None:
        # TODO: Make it impossible to have
        # more than one idle task in the runqueue.
        self.append(task)

    def retrieve(self) -> Task:
        task = self.pop()
        if task.is_idle():
            self.append(task)
        return task

    def increment_current_size(self, amount: int = 1):
        self._current_size += amount

    def decrement_current_size(self, amount: int = 1):
        self._current_size -= amount

    def get_current_size(self) -> int:
        return self._current_size

    def get_worker_id(self) -> int:
        return self._worker_id


class Runqueues(dict[int, Runqueue]):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self._logger = logging.getLogger(__name__)

    def get_by_id(self, worker_id: int) -> Runqueue:
        rq = self.get(worker_id)
        match rq:
            case None:
                self._logger.error(f"Runqueue not found for worker {worker_id}.")
                raise SystemExit
            case _:
                return rq
