"""
Iterator Pattern

Provides a way to access the elements of an aggregate object sequentially without exposing its underlying representation.
Python has built-in iterator protocol (__iter__, __next__).

Use when:
- You want to access a collection's contents without exposing its internal structure
- You want to provide multiple traversals over a collection
- You want to provide a uniform interface for traversing different collections

Pythonic: Use __iter__ and __next__, or use generators with yield
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Iterator


class IteratorInterface(ABC):
    """Iterator interface."""

    @abstractmethod
    def __iter__(self) -> "IteratorInterface":
        pass

    @abstractmethod
    def __next__(self) -> Any:
        pass


class ConcreteIterator(IteratorInterface):
    def __init__(self, collection: list[Any]) -> None:
        self._collection = collection
        self._position = 0

    def __iter__(self) -> IteratorInterface:
        return self

    def __next__(self) -> Any:
        if self._position >= len(self._collection):
            raise StopIteration
        item = self._collection[self._position]
        self._position += 1
        return item


class ReversedIterator(IteratorInterface):
    """Iterates in reverse order."""

    def __init__(self, collection: list[Any]) -> None:
        self._collection = collection
        self._position = len(collection) - 1

    def __iter__(self) -> IteratorInterface:
        return self

    def __next__(self) -> Any:
        if self._position < 0:
            raise StopIteration
        item = self._collection[self._position]
        self._position -= 1
        return item


class WordsCollection:
    """Collection with custom iterator."""

    def __init__(self) -> None:
        self._words: list[str] = []

    def add(self, word: str) -> None:
        self._words.append(word)

    def __iter__(self) -> IteratorInterface:
        return ConcreteIterator(self._words)

    def get_reverse_iterator(self) -> IteratorInterface:
        return ReversedIterator(self._words)


def pythonic_iteration() -> None:
    """Python's built-in iterator protocol."""
    print("=== Pythonic Iteration ===")

    class Count:
        def __init__(self, max: int) -> None:
            self.max = max
            self.current = 0

        def __iter__(self):
            return self

        def __next__(self):
            if self.current >= self.max:
                raise StopIteration
            result = self.current
            self.current += 1
            return result

    for i in Count(5):
        print(f"  {i}")


def generator_example() -> None:
    """Using generators for iteration."""
    print("\n=== Generator Example ===")

    def fibonacci(n: int) -> Iterator[int]:
        a, b = 0, 1
        for _ in range(n):
            yield a
            a, b = b, a + b

    for num in fibonacci(10):
        print(f"  {num}")


class TreeNode:
    def __init__(self, value: Any, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.value = value
        self.left = left
        self.right = right


class TreeIterator:
    """In-order tree traversal."""

    def __init__(self, root: TreeNode) -> None:
        self._stack: list[TreeNode] = []
        self._current = root

    def __iter__(self):
        return self

    def __next__(self) -> Any:
        while self._current or self._stack:
            while self._current:
                self._stack.append(self._current)
                self._current = self._current.left
            node = self._stack.pop()
            self._current = node.right
            return node.value
        raise StopIteration


if __name__ == "__main__":
    collection = WordsCollection()
    collection.add("Hello")
    collection.add("World")
    collection.add("!")

    print("=== Forward Iteration ===")
    for word in collection:
        print(f"  {word}")

    print("\n=== Reverse Iteration ===")
    for word in collection.get_reverse_iterator():
        print(f"  {word}")

    pythonic_iteration()
    generator_example()

    print("\n=== Tree Traversal ===")
    tree = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6), TreeNode(7)))
    for value in TreeIterator(tree):
        print(f"  {value}", end=" ")
    print()
