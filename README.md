# Scheduler

> Generic task scheduling.

## Usage

| Command | Description |
|:--------|:------------|
| `make run` | Run the application |
| `make format` | Format the entire codebase |
| `make check` | Run static analysis / lint checks |
| `make help` | List all available targets |

## Current properties

Scheduler current decisions:
- Load balance the tasks accross the workers. The least loaded worker receive the next task to run.
- First In First Out (FIFO) strategy for worker when it pulls a new task for its assigned runqueue in the scheduler via the scheduler **run** method.

## Scheduler public API

- **def scheduling.scheduler.Scheduler.run(worker_id: int) -> Task**: Get new task.
- **def scheduling.scheduler.Scheduler.enqueue_task(task: Task) -> None**: Add new task.
- **async def scheduling.scheduler.Scheduler.wait_on_event(worker_id: int) -> None**: Wait for wake/sleep signal.
