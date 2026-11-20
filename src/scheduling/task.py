class Task:
    def __init__(self, id: int, idle: bool = False) -> None:
        self._idle = idle
        self._id = id

    def is_idle(self) -> bool:
        return self._idle

    def get_id(self) -> int:
        return self._id
