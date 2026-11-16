import logging

from scheduling.scheduler import Scheduler
from scheduling.task import Task, Tasks


def main() -> None:
    logging.basicConfig(level="INFO")
    tasks: Tasks = Tasks([Task()])
    scheduler = Scheduler(tasks)
    scheduler.run()
