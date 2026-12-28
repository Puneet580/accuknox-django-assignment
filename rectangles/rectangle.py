from collections.abc import Iterator
from dataclasses import dataclass


@dataclass(frozen=True)
class Rectangle:
    length: int
    width: int

    def __post_init__(self):
        if type(self.length) is not int or type(self.width) is not int:
            raise TypeError("length and width must be integers")

    def __iter__(self) -> Iterator[dict[str, int]]:
        yield {"length": self.length}
        yield {"width": self.width}
