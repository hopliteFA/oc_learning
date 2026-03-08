"""
Decorator Pattern

Attaches additional responsibilities to an object dynamically.
Decorators provide a flexible alternative to subclassing for extending functionality.

Use when:
- You need to add responsibilities to individual objects dynamically and transparently
- For responsibilities that can be withdrawn
- When extension by subclassing is impractical

Pythonic: Built-in @decorator syntax, but this shows the GoF pattern
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from functools import wraps


class Component(ABC):
    """Base interface for objects that can have responsibilities added."""

    @abstractmethod
    def operation(self) -> str:
        pass


class ConcreteComponent(Component):
    """The object to be decorated."""

    def operation(self) -> str:
        return "ConcreteComponent"


class Decorator(Component):
    """Base decorator - maintains reference to Component and delegates work."""

    def __init__(self, component: Component) -> None:
        self._component = component

    @property
    def component(self) -> Component:
        return self._component

    def operation(self) -> str:
        return self._component.operation()


class ConcreteDecoratorA(Decorator):
    """Adds responsibilities before calling the wrapped component."""

    def operation(self) -> str:
        return f"ConcreteDecoratorA({self.component.operation()})"


class ConcreteDecoratorB(Decorator):
    """Adds responsibilities after calling the wrapped component."""

    def operation(self) -> str:
        return f"{self.component.operation()}ConcreteDecoratorB"


class LoggingDecorator(Decorator):
    """Practical example - adds logging to any component."""

    def operation(self) -> str:
        result = self.component.operation()
        print(f"  [LOG] operation returned: {result}")
        return result


def python_decorator(func):
    """Python's built-in decorator syntax - more idiomatic."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"  [PYTHON DECORATOR] Before calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"  [PYTHON DECORATOR] After calling {func.__name__}")
        return result
    return wrapper


@python_decorator
def simple_function() -> str:
    return "simple result"


class DataSource(ABC):
    """Real-world example: Data source with decorators."""

    @abstractmethod
    def write(self, data: str) -> None:
        pass

    @abstractmethod
    def read(self) -> str:
        pass


class FileDataSource(DataSource):
    """Writes to a file."""

    def __init__(self, filename: str) -> None:
        self._filename = filename
        self._data = ""

    def write(self, data: str) -> None:
        self._data = data

    def read(self) -> str:
        return self._data


class DataSourceDecorator(DataSource):
    """Base decorator for data sources."""

    def __init__(self, wrappee: DataSource) -> None:
        self._wrappee = wrappee

    def write(self, data: str) -> None:
        self._wrappee.write(data)

    def read(self) -> str:
        return self._wrappee.read()


class EncryptionDecorator(DataSourceDecorator):
    """Adds encryption."""

    def write(self, data: str) -> None:
        encrypted = f"encrypted({data})"
        self._wrappee.write(encrypted)

    def read(self) -> str:
        data = self._wrappee.read()
        return data.replace("encrypted(", "").replace(")", "")


class CompressionDecorator(DataSourceDecorator):
    """Adds compression."""

    def write(self, data: str) -> None:
        compressed = f"compressed({data})"
        self._wrappee.write(compressed)

    def read(self) -> str:
        data = self._wrappee.read()
        return data.replace("compressed(", "").replace(")", "")


if __name__ == "__main__":
    print("=== GoF Decorator Pattern ===")
    component = ConcreteComponent()
    decorated_a = ConcreteDecoratorA(component)
    decorated_b = ConcreteDecoratorB(decorated_a)
    print(f"  Result: {decorated_b.operation()}")

    print("\n=== Python Decorator ===")
    result = simple_function()

    print("\n=== Real-world Example ===")
    source = FileDataSource("data.txt")
    source.write("sensitive data")

    encrypted = EncryptionDecorator(source)
    encrypted.write("sensitive data")
    print(f"  After encryption: {encrypted.read()}")

    compressed = CompressionDecorator(encrypted)
    compressed.write("sensitive data")
    print(f"  After compression + encryption: {compressed.read()}")
