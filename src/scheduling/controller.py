import logging

import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel

from scheduling.core.scheduler import Scheduler
from scheduling.core.task import Task

app = FastAPI()

_logger = logging.getLogger(__name__)


class InputTask(BaseModel):
    id: int


@app.get("/")
def root():
    return {"message": "Welcome! Let's schedule some tasks."}


@app.post("/tasks/")
async def add_task(input_task: InputTask):
    # TODO: post task via scheduler.enqueue_task(task=task)
    _logger.debug(f"Controller got task[{input_task.id}]")
    await app.state.scheduler.enqueue_task(task=Task(id=input_task.id))


def controller(scheduler: Scheduler) -> uvicorn.Server:
    _logger.debug("Controller started.")
    app.state.scheduler = scheduler
    uvicorn_cfg = uvicorn.Config(app=app, host="0.0.0.0", port=8000, log_level="debug")
    server = uvicorn.Server(uvicorn_cfg)
    return server
