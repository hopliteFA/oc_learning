"""
Composite Pattern

Composes objects into tree structures to represent part-whole hierarchies.
Lets clients treat individual objects and compositions uniformly.

Use when:
- You want to represent part-whole hierarchies of objects
- You want clients to ignore the difference between compositions and individual objects
- The structure can have any level of nesting

Pythonic: Can use Protocol for typing, or simple duck typing
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class Graphic(ABC):
    """Component - defines interface for all objects."""

    @abstractmethod
    def draw(self) -> None:
        pass

    @abstractmethod
    def move(self, x: int, y: int) -> None:
        pass


class Dot(Graphic):
    """Leaf - represents a simple graphic."""

    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y

    def draw(self) -> None:
        print(f"  Drawing Dot at ({self.x}, {self.y})")

    def move(self, x: int, y: int) -> None:
        self.x = x
        self.y = y


class Circle(Graphic):
    """Leaf - circle with radius."""

    def __init__(self, x: int, y: int, radius: int) -> None:
        self.x = x
        self.y = y
        self.radius = radius

    def draw(self) -> None:
        print(f"  Drawing Circle at ({self.x}, {self.y}) radius {self.radius}")

    def move(self, x: int, y: int) -> None:
        self.x = x
        self.y = y


class CompoundGraphic(Graphic):
    """Composite - contains group of child graphics."""

    def __init__(self) -> None:
        self._children: list[Graphic] = []

    def add(self, graphic: Graphic) -> None:
        self._children.append(graphic)

    def remove(self, graphic: Graphic) -> None:
        self._children.remove(graphic)

    def draw(self) -> None:
        print("  Drawing CompoundGraphic:")
        for child in self._children:
            child.draw()

    def move(self, x: int, y: int) -> None:
        for child in self._children:
            child.move(x, y)

    def get_children(self) -> list[Graphic]:
        return self._children.copy()


class ImageEditor:
    """Client - works with graphics through Component interface."""

    def __init__(self) -> None:
        self._canvas = CompoundGraphic()

    def load(self) -> None:
        dot1 = Dot(1, 2)
        dot2 = Dot(5, 6)
        circle = Circle(10, 10, 5)

        group = CompoundGraphic()
        group.add(dot1)
        group.add(dot2)
        group.add(circle)

        self._canvas.add(group)
        print("Loaded into canvas")

    def draw(self) -> None:
        print("Drawing canvas:")
        self._canvas.draw()

    def move_all(self, x: int, y: int) -> None:
        self._canvas.move(x, y)


if __name__ == "__main__":
    print("=== Composite Pattern ===")
    editor = ImageEditor()
    editor.load()
    editor.draw()

    print("\n=== After moving ===")
    editor.move_all(100, 100)
    editor.draw()
