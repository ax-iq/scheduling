import logging
from asyncio import Event


class Events(dict[int, Event]):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self._logger = logging.getLogger(__name__)

    def get_by_worker_id(self, id: int) -> Event:
        event = self.get(id)
        match event:
            case None:
                self._logger.error(f"Event handler not found for worker: {id}")
                raise SystemExit
            case _:
                return event
