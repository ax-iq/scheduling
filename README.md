# Scheduling

> Generic task scheduling.

## Usage

| Command | Description |
|:--------|:------------|
| `make run` | Run the application |
| `make format` | Format the entire codebase |
| `make check` | Run static analysis / lint checks |
| `make help` | List all available targets |

## Scheduler

### Current properties

Scheduler current decisions:
- Load balance the tasks accross the workers. The least loaded worker runqueue receive the new task.
- First In First Out (FIFO) scheduling strategy. It is executed when a worker requests a new task from the scheduler via the scheduler **run** method. The execution is done over the worker's assigned runqueue.

### Public API

| Function | Description |
|:--------|:------------|
| `core.scheduler.Scheduler.enqueue_task(task: Task) -> None` | Add new task |
| `core.scheduler.Scheduler.run(worker_id: int) -> Task` | Get new task. |
| `async core.scheduler.Scheduler.wait_on_event(worker_id: int) -> None` | Wait for wake/sleep signal |
