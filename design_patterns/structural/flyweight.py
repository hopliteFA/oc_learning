"""
Flyweight Pattern

Uses sharing to support large numbers of fine-grained objects efficiently.
Common state (intrinsic) is shared; unique state (extrinsic) is passed in.

Use when:
- An application uses a large number of objects with significant storage costs
- Most object state can be made extrinsic
- You need to identify shared objects

Pythonic: Caching, object pooling, __slots__ for memory efficiency
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class TreeType(ABC):
    """Flyweight - shared state (intrinsic)."""

    @abstractmethod
    def draw(self, canvas: Any, x: int, y: int) -> None:
        pass


class ConcreteTreeType(TreeType):
    """Concrete flyweight."""

    def __init__(self, name: str, color: str, texture: str) -> None:
        self.name = name
        self.color = color
        self.texture = texture

    def draw(self, canvas: Any, x: int, y: int) -> None:
        print(f"  Drawing {self.color} {self.name} tree at ({x}, {y}) with {self.texture}")


class TreeFactory:
    """
    Flyweight Factory - manages shared tree types.
    Ensures we only create one instance of each tree type.
    """

    def __init__(self) -> None:
        self._tree_types: dict[str, TreeType] = {}

    def get_tree_type(self, name: str, color: str, texture: str) -> TreeType:
        key = f"{name}_{color}_{texture}"
        if key not in self._tree_types:
            self._tree_types[key] = ConcreteTreeType(name, color, texture)
            print(f"  Created new TreeType: {key}")
        return self._tree_types[key]

    def get_type_count(self) -> int:
        return len(self._tree_types)


class Tree:
    """
    Context - contains unique state (extrinsic).
    References shared flyweight for common data.
    """

    def __init__(self, x: int, y: int, tree_type: TreeType) -> None:
        self.x = x
        self.y = y
        self.tree_type = tree_type

    def draw(self, canvas: Any) -> None:
        self.tree_type.draw(canvas, self.x, self.y)


class Forest:
    """Client - manages tree objects."""

    def __init__(self) -> None:
        self._trees: list[Tree] = []
        self._factory = TreeFactory()

    def plant_tree(self, x: int, y: int, name: str, color: str, texture: str) -> None:
        tree_type = self._factory.get_tree_type(name, color, texture)
        tree = Tree(x, y, tree_type)
        self._trees.append(tree)

    def draw(self, canvas: Any = None) -> None:
        print("Drawing forest:")
        for tree in self._trees:
            tree.draw(canvas)

    def get_unique_type_count(self) -> int:
        return self._factory.get_type_count()


class User:
    """Example: User objects with shared roles (flyweight)."""

    _roles_cache: dict[str, list[str]] = {}

    def __init__(self, name: str, role_names: list[str]) -> None:
        self.name = name
        self._roles: list[str] = []
        for role_name in role_names:
            if role_name not in self._roles_cache:
                self._roles_cache[role_name] = [f"permission_{i}" for i in range(100)]
            self._roles.append(role_name)

    def get_permissions(self) -> list[str]:
        result = []
        for role in self._roles:
            result.extend(self._roles_cache[role])
        return result


if __name__ == "__main__":
    print("=== Flyweight Pattern ===")
    forest = Forest()

    print("Planting trees:")
    forest.plant_tree(1, 2, "Oak", "Green", "rough")
    forest.plant_tree(3, 4, "Oak", "Green", "rough")
    forest.plant_tree(5, 6, "Pine", "Dark Green", "smooth")
    forest.plant_tree(7, 8, "Oak", "Green", "rough")
    forest.plant_tree(9, 10, "Birch", "Yellow", "smooth")

    forest.draw()
    print(f"\nUnique tree types created: {forest.get_unique_type_count()}")

    print("\n=== User Roles Example ===")
    users = [
        User("Alice", ["admin", "editor"]),
        User("Bob", ["editor"]),
        User("Charlie", ["admin"]),
    ]
    print(f"  Created {len(users)} users with shared role data")
