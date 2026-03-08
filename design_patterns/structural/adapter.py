"""
Adapter Pattern

Converts the interface of a class into another interface that clients expect.
Lets classes work together that couldn't otherwise because of incompatible interfaces.

Use when:
- You want to use an existing class but its interface isn't compatible
- You want to create a reusable class that cooperates with unrelated classes
- You need to integrate third-party components

Pythonic: Can use composition, duck typing, or even simple function wrappers
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class Target(ABC):
    """Target defines the domain-specific interface that Client uses."""

    @abstractmethod
    def request(self) -> str:
        pass


class Adaptee:
    """The Adaptee - existing class with incompatible interface."""

    def specific_request(self) -> str:
        return ".eetpadA eht fo roivaheb laicepS"


class Adapter(Target):
    """Adapter adapts Adaptee interface to Target interface."""

    def __init__(self, adaptee: Adaptee) -> None:
        self._adaptee = adaptee

    def request(self) -> str:
        return f"Adapter: (TRANSLATED) {self._adaptee.specific_request()[::-1]}"


class RoundPeg:
    """Round peg for round holes."""

    def __init__(self, radius: int) -> None:
        self.radius = radius

    def get_radius(self) -> int:
        return self.radius


class SquarePeg:
    """Square peg - incompatible with round holes."""

    def __init__(self, width: int) -> None:
        self.width = width

    def get_width(self) -> int:
        return self.width


class SquarePegAdapter(RoundPeg):
    """
    Adapter - makes SquarePeg work with RoundPeg interface.
    Uses composition.
    """

    def __init__(self, peg: SquarePeg) -> None:
        super().__init__(peg.get_width() // 2)
        self._peg = peg

    def get_radius(self) -> int:
        return self._peg.get_width() * 2**0.5 / 2


def client_code(target: Target) -> None:
    print(target.request())


if __name__ == "__main__":
    print("=== Class Adapter ===")
    adaptee = Adaptee()
    adapter = Adapter(adaptee)
    client_code(adapter)

    print("\n=== Geometric Adapter ===")
    round_peg = RoundPeg(10)
    print(f"  Round peg radius: {round_peg.get_radius()}")

    square_peg = SquarePeg(10)
    adapter_peg = SquarePegAdapter(square_peg)
    print(f"  Square peg (adapted) radius: {adapter_peg.get_radius():.2f}")
