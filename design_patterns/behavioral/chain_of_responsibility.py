"""
Chain of Responsibility Pattern

Avoids coupling the sender of a request to its receiver by giving multiple objects a chance to handle the request.
Chain the receiving objects and pass the request along the chain until an object handles it.

Use when:
- More than one object may handle a request
- You want to issue a request without specifying the receiver explicitly
- You want to let handlers be determined dynamically
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class Handler(ABC):
    """Handler interface."""

    def __init__(self) -> None:
        self._next_handler: Handler | None = None

    def set_next(self, handler: Handler) -> Handler:
        self._next_handler = handler
        return handler

    def handle(self, request: str) -> str | None:
        if self._next_handler:
            return self._next_handler.handle(request)
        return None


class AbstractHandler(Handler):
    """Abstract implementation with common logic."""

    @abstractmethod
    def _handle(self, request: str) -> str | None:
        pass

    def handle(self, request: str) -> str | None:
        result = self._handle(request)
        if result is None:
            return super().handle(request)
        return result


class MonkeyHandler(AbstractHandler):
    def _handle(self, request: str) -> str | None:
        if request == "Banana":
            return f"Monkey: I'll eat the {request}"
        return None


class SquirrelHandler(AbstractHandler):
    def _handle(self, request: str) -> str | None:
        if request == "Nut":
            return f"Squirrel: I'll eat the {request}"
        return None


class CatHandler(AbstractHandler):
    def _handle(self, request: str) -> str | None:
        if request == "Fish":
            return f"Cat: I'll eat the {request}"
        return None


def client_code(handler: Handler) -> None:
    """Client code works with any handler."""
    for food in ["Nut", "Banana", "Cup of coffee"]:
        result = handler.handle(food)
        if result:
            print(f"  {result}")
        else:
            print(f"  {food} was left untouched")


class AuthHandler(Handler):
    """Example: Authentication chain."""

    def handle(self, request: dict[str, Any]) -> bool | None:
        if not request.get("token"):
            print("  AuthHandler: No token provided")
            return False
        print("  AuthHandler: Token validated")
        return super().handle(request)


class ValidationHandler(Handler):
    def handle(self, request: dict[str, Any]) -> bool | None:
        if not request.get("data"):
            print("  ValidationHandler: No data provided")
            return False
        print("  ValidationHandler: Data validated")
        return super().handle(request)


class ProcessingHandler(Handler):
    def handle(self, request: dict[str, Any]) -> bool | None:
        print(f"  ProcessingHandler: Processing {request.get('data')}")
        return True


if __name__ == "__main__":
    print("=== Chain of Responsibility ===")
    monkey = MonkeyHandler()
    squirrel = SquirrelHandler()
    cat = CatHandler()

    monkey.set_next(squirrel).set_next(cat)
    client_code(monkey)

    print("\n=== Auth Chain ===")
    auth = AuthHandler()
    validation = ValidationHandler()
    processing = ProcessingHandler()

    auth.set_next(validation).set_next(processing)

    print("Valid request:")
    auth.handle({"token": "abc123", "data": "test"})

    print("\nInvalid request (no token):")
    auth.handle({"data": "test"})

    print("\nInvalid request (no data):")
    auth.handle({"token": "abc123"})
