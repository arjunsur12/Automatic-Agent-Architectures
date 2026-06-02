"""LRU cache implementation."""


class LRUCache:
    """A least-recently-used cache.

    See README.md in the task root for the precise semantics and performance
    requirements.
    """

    def __init__(self, capacity: int) -> None:
        raise NotImplementedError

    def get(self, key: int) -> int:
        raise NotImplementedError

    def put(self, key: int, value: int) -> None:
        raise NotImplementedError
