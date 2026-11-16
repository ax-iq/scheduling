import logging

from scheduling.task import Task, Tasks

logger = logging.getLogger()


class Scheduler:
    def __init__(self, tasks: Tasks):
        self.tasks: Tasks = tasks

    def run(self) -> Task:
        """
        Runs scheduling/selection algorithm on the "tasks"
        collection and returns the selected Task.
        """
        logger.info("Scheduling...")
        task = Task()  # TODO
        return task
