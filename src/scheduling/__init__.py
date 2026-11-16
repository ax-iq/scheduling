import logging

from scheduling.scheduler import Scheduler
from scheduling.task import Task, Tasks


def main() -> None:
    logging.basicConfig(level="INFO")
    scheduler = Scheduler()
    tasks: Tasks = Tasks([Task()])
    scheduler.run(tasks)
