from asyncio import Queue

from scheduling.task import Task

Runqueue = Queue[Task]

Runqueues = dict[int, Runqueue]
