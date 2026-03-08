"""
Strategy Pattern

Defines a family of algorithms, encapsulates each one, and makes them interchangeable.
Strategy lets the algorithm vary independently from clients that use it.

Use when:
- You need different variants of an algorithm
- You want to isolate the business logic of a class from the implementation details
- A class has many behaviors represented as multiple conditional statements
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class Strategy(ABC):
    """Strategy interface."""

    @abstractmethod
    def execute(self, data: list[Any]) -> Any:
        pass


class ConcreteStrategyA(Strategy):
    """Sort ascending."""

    def execute(self, data: list[Any]) -> list[Any]:
        return sorted(data)


class ConcreteStrategyB(Strategy):
    """Sort descending."""

    def execute(self, data: list[Any]) -> list[Any]:
        return sorted(data, reverse=True)


class ConcreteStrategyC(Strategy):
    """Return original (no change)."""

    def execute(self, data: list[Any]) -> list[Any]:
        return data.copy()


class Context:
    """Configured with a Strategy and maintains reference to it."""

    def __init__(self, strategy: Strategy) -> None:
        self._strategy = strategy

    @property
    def strategy(self) -> Strategy:
        return self._strategy

    @strategy.setter
    def strategy(self, strategy: Strategy) -> None:
        self._strategy = strategy

    def do_something(self, data: list[Any]) -> list[Any]:
        return self._strategy.execute(data)


class CompressionStrategy(ABC):
    """Example: Compression algorithms."""

    @abstractmethod
    def compress(self, file_path: str) -> bytes:
        pass


class ZipCompression(CompressionStrategy):
    def compress(self, file_path: str) -> bytes:
        return b"zip_compressed_data"


class GzipCompression(CompressionStrategy):
    def compress(self, file_path: str) -> bytes:
        return b"gzip_compressed_data"


class NoCompression(CompressionStrategy):
    def compress(self, file_path: str) -> bytes:
        return b"uncompressed_data"


class FileCompressor:
    """Compressor that can use different strategies."""

    def __init__(self, strategy: CompressionStrategy) -> None:
        self._strategy = strategy

    def compress_file(self, file_path: str) -> bytes:
        print(f"  Compressing {file_path} with {self._strategy.__class__.__name__}")
        return self._strategy.compress(file_path)

    def set_strategy(self, strategy: CompressionStrategy) -> None:
        self._strategy = strategy


if __name__ == "__main__":
    print("=== Strategy Pattern ===")
    data = [3, 1, 4, 1, 5, 9, 2, 6]

    context = Context(ConcreteStrategyA())
    print(f"Original: {data}")
    print(f"Ascending: {context.do_something(data)}")

    context.strategy = ConcreteStrategyB()
    print(f"Descending: {context.do_something(data)}")

    print("\n=== Compression Example ===")
    compressor = FileCompressor(ZipCompression())
    compressor.compress_file("document.txt")

    compressor.set_strategy(GzipCompression())
    compressor.compress_file("document.txt")
