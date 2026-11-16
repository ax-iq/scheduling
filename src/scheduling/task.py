from collections import deque


class Task:
    pass


# Tasks is usually a tree.
Tasks = deque[Task]
