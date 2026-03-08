"""
Prototype Pattern

Creates new objects by cloning an existing object (prototype), rather than using constructors.
This is built into Python via the copy module.

Use when:
- When object creation is expensive (database calls, complex computation)
- When you need to avoid subclassing to create objects
- When instances can have one of few possible states

Pythonic: Use copy.copy() and copy.deepcopy() from the standard library
"""

from __future__ import annotations

import copy
from abc import ABC, abstractmethod


class Prototype(ABC):
    """Prototype interface."""

    @abstractmethod
    def clone(self) -> Prototype:
        pass


class Document(Prototype):
    """Concrete prototype - Document."""

    def __init__(self, title: str = "", content: str = "", metadata: dict[str, str] | None = None) -> None:
        self.title = title
        self.content = content
        self.metadata = metadata or {}

    def clone(self) -> Document:
        """Create a shallow copy."""
        return copy.copy(self)

    def deep_clone(self) -> Document:
        """Create a deep copy."""
        return copy.deepcopy(self)

    def __repr__(self) -> str:
        return f"Document(title='{self.title}', metadata={self.metadata})"


class Shape(Prototype):
    """Concrete prototype - Shape with position."""

    def __init__(self, x: int = 0, y: int = 0, color: str = "black") -> None:
        self.x = x
        self.y = y
        self.color = color

    def clone(self) -> Shape:
        return copy.copy(self)

    def __repr__(self) -> str:
        return f"Shape(x={self.x}, y={self.y}, color='{self.color}')"


class Rectangle(Shape):
    """Rectangle extends Shape."""

    def __init__(self, x: int = 0, y: int = 0, color: str = "black", width: int = 0, height: int = 0) -> None:
        super().__init__(x, y, color)
        self.width = width
        self.height = height

    def clone(self) -> Rectangle:
        return copy.copy(self)

    def __repr__(self) -> str:
        return f"Rectangle({self.x}, {self.y}, '{self.color}', {self.width}x{self.height})"


class PrototypeRegistry:
    """
    Registry for storing prototypes.
    Allows clients to clone pre-defined prototypes.
    """

    def __init__(self) -> None:
        self._prototypes: dict[str, Prototype] = {}

    def register(self, name: str, prototype: Prototype) -> None:
        self._prototypes[name] = prototype

    def unregister(self, name: str) -> None:
        del self._prototypes[name]

    def clone(self, name: str) -> Prototype:
        if name not in self._prototypes:
            raise KeyError(f"Prototype '{name}' not found")
        return self._prototypes[name].clone()


if __name__ == "__main__":
    print("=== Shallow Copy ===")
    doc1 = Document("Report", "Content here", {"author": "Alice"})
    doc2 = doc1.clone()
    doc2.title = "Report v2"
    doc2.metadata["editor"] = "Bob"
    print(f"  Original: {doc1}")
    print(f"  Clone:    {doc2}")
    print(f"  Same metadata dict? {doc1.metadata is doc2.metadata}")

    print("\n=== Deep Copy ===")
    doc3 = doc1.deep_clone()
    doc3.title = "Report v3"
    doc3.metadata["reviewer"] = "Charlie"
    print(f"  Original: {doc1}")
    print(f"  Deep clone: {doc3}")
    print(f"  Same metadata dict? {doc1.metadata is doc3.metadata}")

    print("\n=== Prototype Registry ===")
    registry = PrototypeRegistry()
    registry.register("rect", Rectangle(10, 10, "red", 100, 50))
    registry.register("doc", Document("Template", ""))

    rect_clone = registry.clone("rect")
    rect_clone.x = 50
    print(f"  Registry rect: {registry._prototypes['rect']}")
    print(f"  Cloned rect:    {rect_clone}")

    print("\n=== Shape Cloning ===")
    rect1 = Rectangle(0, 0, "blue", 200, 100)
    rect2 = rect1.clone()
    rect2.color = "green"
    print(f"  Original: {rect1}")
    print(f"  Clone:    {rect2}")
