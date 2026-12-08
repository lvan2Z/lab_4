from collections.abc import Iterable
from typing import Any


def traverse_nested(value: Any) -> Iterable[Any]:
    if isinstance(value, (list, tuple)):
        for item in value:
            yield from traverse_nested(item)
    elif isinstance(value, dict):
        for key, item in value.items():
            yield key
            yield from traverse_nested(item)
    else:
        yield value
