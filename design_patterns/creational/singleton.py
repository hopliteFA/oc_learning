"""
Singleton Pattern

Ensures a class has only one instance and provides a global point of access to it.

Use when:
- Exactly one object is needed to coordinate actions (e.g., config manager, connection pool)
- You need stricter control over global variables

Pythonic alternatives: Module-level singleton, Borg pattern, metaclass
"""

from __future__ import annotations

from typing import Any


class Singleton:
    """Classic singleton using __new__ override."""

    _instance: Singleton | None = None

    def __new__(cls, *args: Any, **kwargs: Any) -> Singleton:
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, value: str = "") -> None:
        if not hasattr(self, "initialized"):
            self.value = value
            self.initialized = True


class SingletonMeta(type):
    """Singleton using metaclass - more Pythonic approach."""

    _instances: dict[type, object] = {}

    def __call__(cls, *args: Any, **kwargs: Any) -> object:
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class ConfigManager(metaclass=SingletonMeta):
    """Practical example: Configuration manager singleton."""

    def __init__(self) -> None:
        if not hasattr(self, "_config"):
            self._config: dict[str, str] = {}

    def set(self, key: str, value: str) -> None:
        self._config[key] = value

    def get(self, key: str) -> str | None:
        return self._config.get(key)

    def all(self) -> dict[str, str]:
        return self._config.copy()


class Borg:
    """
    Borg pattern - all instances share state, but are different objects.
    Different from singleton: allows testing with fresh instances.
    """

    _shared_state: dict[str, Any] = {}

    def __init__(self) -> None:
        self.__dict__ = self._shared_state


def singleton_function() -> Singleton:
    """Module-level singleton - simplest Python approach."""
    if not hasattr(singleton_function, "_instance"):
        singleton_function._instance = Singleton("module_singleton")
    return singleton_function._instance


if __name__ == "__main__":
    print("=== Classic Singleton ===")
    s1 = Singleton("first")
    s2 = Singleton("second")
    print(f"  s1.value: {s1.value}")
    print(f"  s2.value: {s2.value}")
    print(f"  s1 is s2: {s1 is s2}")

    print("\n=== Metaclass Singleton ===")
    c1 = ConfigManager()
    c1.set("debug", "true")
    c2 = ConfigManager()
    c2.set("timeout", "30")
    print(f"  c1.get('debug'): {c1.get('debug')}")
    print(f"  c2.get('timeout'): {c2.get('timeout')}")
    print(f"  c1 is c2: {c1 is c2}")

    print("\n=== Borg Pattern ===")
    b1 = Borg()
    b1.value = "shared"
    b2 = Borg()
    print(f"  b1.value: {b1.value}")
    print(f"  b2.value: {b2.value}")
    print(f"  b1 is b2: {b1 is b2}")
    print(f"  b1.__dict__ is b2.__dict__: {b1.__dict__ is b2.__dict__}")

    print("\n=== Function-based Singleton ===")
    f1 = singleton_function()
    f2 = singleton_function()
    print(f"  f1 is f2: {f1 is f2}")
