from collections import deque


class Task:
    pass


# Backlog is usually a tree.
class Backlog(deque[Task]):
    def __init__(self) -> None:
        pass

    def add(self, task: Task) -> None:
        self.appendleft(task)
