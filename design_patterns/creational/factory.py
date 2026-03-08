"""
Factory Method Pattern

Defines an interface for creating an object, but lets subclasses decide which class to instantiate.
Factory Method lets a class defer instantiation to subclasses.

Use when:
- A class cannot anticipate the class of objects it must create
- Subclasses should specify the objects they create
- You want to delegate responsibility to helper subclasses
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from enum import Enum, auto


class Product(ABC):
    """Abstract product interface."""

    @abstractmethod
    def operation(self) -> str:
        pass


class ConcreteProductA(Product):
    def operation(self) -> str:
        return "ConcreteProductA operation"


class ConcreteProductB(Product):
    def operation(self) -> str:
        return "ConcreteProductB operation"


class ConcreteProductC(Product):
    def operation(self) -> str:
        return "ConcreteProductC operation"


class ProductType(Enum):
    TYPE_A = auto()
    TYPE_B = auto()
    TYPE_C = auto()


class SimpleFactory:
    """
    Simple Factory - not a GoF pattern, but commonly used.
    Centralizes object creation in one place.
    """

    @staticmethod
    def create_product(product_type: ProductType) -> Product:
        match product_type:
            case ProductType.TYPE_A:
                return ConcreteProductA()
            case ProductType.TYPE_B:
                return ConcreteProductB()
            case ProductType.TYPE_C:
                return ConcreteProductC()
            case _:
                raise ValueError(f"Unknown product type: {product_type}")


class Creator(ABC):
    """
    Abstract creator - declares the factory method.
    May define a default implementation that returns a default product.
    """

    @abstractmethod
    def factory_method(self) -> Product:
        """Factory method to create product objects."""
        pass

    def some_operation(self) -> str:
        """Template method using the factory."""
        product = self.factory_method()
        return f"Creator: {product.operation()}"


class ConcreteCreatorA(Creator):
    """Creates ConcreteProductA."""

    def factory_method(self) -> Product:
        return ConcreteProductA()


class ConcreteCreatorB(Creator):
    """Creates ConcreteProductB."""

    def factory_method(self) -> Product:
        return ConcreteProductB()


def client_code(creator: Creator) -> None:
    """Client code works with any Creator subclass."""
    print(f"Client: {creator.some_operation()}")


if __name__ == "__main__":
    print("=== Simple Factory ===")
    product_a = SimpleFactory.create_product(ProductType.TYPE_A)
    product_b = SimpleFactory.create_product(ProductType.TYPE_B)
    print(f"  {product_a.operation()}")
    print(f"  {product_b.operation()}")

    print("\n=== Factory Method ===")
    client_code(ConcreteCreatorA())
    client_code(ConcreteCreatorB())
