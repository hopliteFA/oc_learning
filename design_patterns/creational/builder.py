"""
Builder Pattern

Separates the construction of a complex object from its representation, allowing the same construction process
to create different representations.

Use when:
- Algorithm for creating a complex object should be independent of the parts that make up the object
- Construction process must allow different representations for the object
- You want to isolate complex construction code from business logic

Pythonic: Can use named parameters, dataclasses, or chainable methods
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class House:
    """Product - the complex object being built."""
    walls: str = ""
    roof: str = ""
    windows: int = 0
    doors: int = 0
    has_garage: bool = False
    has_pool: bool = False
    floors: int = 1

    def __str__(self) -> str:
        features = []
        if self.has_garage:
            features.append("garage")
        if self.has_pool:
            features.append("pool")
        return (
            f"House({self.floors} floor(s), {self.walls} walls, {self.roof} roof, "
            f"{self.windows} windows, {self.doors} doors, {', '.join(features) if features else 'no extras'})"
        )


class Builder(ABC):
    """Abstract builder interface."""

    @abstractmethod
    def reset(self) -> None:
        pass

    @abstractmethod
    def set_walls(self, material: str) -> None:
        pass

    @abstractmethod
    def set_roof(self, style: str) -> None:
        pass

    @abstractmethod
    def set_windows(self, count: int) -> None:
        pass

    @abstractmethod
    def set_doors(self, count: int) -> None:
        pass

    @abstractmethod
    def add_garage(self) -> None:
        pass

    @abstractmethod
    def add_pool(self) -> None:
        pass

    @abstractmethod
    def set_floors(self, count: int) -> None:
        pass


class HouseBuilder(Builder):
    """Concrete builder for houses."""

    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        self._house = House()

    @property
    def result(self) -> House:
        result = self._house
        self.reset()
        return result

    def set_walls(self, material: str) -> None:
        self._house.walls = material

    def set_roof(self, style: str) -> None:
        self._house.roof = style

    def set_windows(self, count: int) -> None:
        self._house.windows = count

    def set_doors(self, count: int) -> None:
        self._house.doors = count

    def add_garage(self) -> None:
        self._house.has_garage = True

    def add_pool(self) -> None:
        self._house.has_pool = True

    def set_floors(self, count: int) -> None:
        self._house.floors = count


class Director:
    """Director defines the order of building steps."""

    def build_minimal_house(self, builder: Builder) -> None:
        builder.set_walls("wood")
        builder.set_roof("flat")
        builder.set_windows(2)
        builder.set_doors(1)

    def build_full_house(self, builder: Builder) -> None:
        builder.set_walls("brick")
        builder.set_roof("pitched")
        builder.set_windows(8)
        builder.set_doors(3)
        builder.add_garage()
        builder.add_pool()
        builder.set_floors(2)


class FluentHouseBuilder:
    """
    Pythonic builder - chainable methods.
    More Pythonic approach using fluent interface.
    Does NOT inherit from Builder due to different return types.
    """

    def __init__(self) -> None:
        self.reset()

    def reset(self) -> FluentHouseBuilder:
        self._house = House()
        return self

    @property
    def result(self) -> House:
        result = self._house
        self.reset()
        return result

    def set_walls(self, material: str) -> FluentHouseBuilder:
        self._house.walls = material
        return self

    def set_roof(self, style: str) -> FluentHouseBuilder:
        self._house.roof = style
        return self

    def set_windows(self, count: int) -> FluentHouseBuilder:
        self._house.windows = count
        return self

    def set_doors(self, count: int) -> FluentHouseBuilder:
        self._house.doors = count
        return self

    def add_garage(self) -> FluentHouseBuilder:
        self._house.has_garage = True
        return self

    def add_pool(self) -> FluentHouseBuilder:
        self._house.has_pool = True
        return self

    def set_floors(self, count: int) -> FluentHouseBuilder:
        self._house.floors = count
        return self


if __name__ == "__main__":
    print("=== Classic Builder Pattern ===")
    director = Director()
    builder = HouseBuilder()

    print("Minimal house:")
    director.build_minimal_house(builder)
    print(f"  {builder.result}")

    print("\nFull house:")
    director.build_full_house(builder)
    print(f"  {builder.result}")

    print("\n=== Fluent Builder (Pythonic) ===")
    house = (
        FluentHouseBuilder()
        .set_walls("stone")
        .set_roof("slate")
        .set_windows(6)
        .set_doors(2)
        .add_garage()
        .set_floors(3)
        .result
    )
    print(f"  {house}")
