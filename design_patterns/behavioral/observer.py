"""
Observer Pattern

Defines a one-to-many dependency between objects so that when one object changes state,
all its dependents are notified and updated automatically.

Use when:
- Changes to an object require changing others, and you don't know how many objects need to change
- An object should notify other objects without assuming who these objects are
- Need loose coupling between subject and observers

Pythonic: Custom event systems, property observers, or use built-in Observable pattern
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Callable


class Observer(ABC):
    """Observer interface."""

    @abstractmethod
    def update(self, message: str) -> None:
        pass


class Subject(ABC):
    """Subject interface - knows its observers."""

    @abstractmethod
    def attach(self, observer: Observer) -> None:
        pass

    @abstractmethod
    def detach(self, observer: Observer) -> None:
        pass

    @abstractmethod
    def notify(self) -> None:
        pass


class ConcreteSubject(Subject):
    """Stores state and sends notifications."""

    def __init__(self) -> None:
        self._observers: list[Observer] = []
        self._state: int = 0

    def attach(self, observer: Observer) -> None:
        self._observers.append(observer)

    def detach(self, observer: Observer) -> None:
        self._observers.remove(observer)

    def notify(self) -> None:
        for observer in self._observers:
            observer.update(f"State changed to {self._state}")

    @property
    def state(self) -> int:
        return self._state

    @state.setter
    def state(self, value: int) -> None:
        self._state = value
        self.notify()


class ConcreteObserverA(Observer):
    def update(self, message: str) -> None:
        print(f"  ConcreteObserverA: {message}")


class ConcreteObserverB(Observer):
    def update(self, message: str) -> None:
        print(f"  ConcreteObserverB: {message}")


class EventSystem:
    """
    Pythonic Observer - using callbacks/events.
    More flexible than ABC-based approach.
    """

    def __init__(self) -> None:
        self._subscribers: dict[str, list[Callable]] = {}

    def subscribe(self, event: str, callback: Callable) -> None:
        if event not in self._subscribers:
            self._subscribers[event] = []
        self._subscribers[event].append(callback)

    def unsubscribe(self, event: str, callback: Callable) -> None:
        if event in self._subscribers:
            self._subscribers[event].remove(callback)

    def publish(self, event: str, data: Any = None) -> None:
        if event in self._subscribers:
            for callback in self._subscribers[event]:
                callback(data)


class Observable:
    """
    Python property-based observer using decorators.
    """

    def __init__(self) -> None:
        self._observers: list[Callable] = []

    def add_observer(self, observer: Callable) -> None:
        self._observers.append(observer)

    def remove_observer(self, observer: Callable) -> None:
        self._observers.remove(observer)

    def notify_observers(self, *args: Any) -> None:
        for observer in self._observers:
            observer(*args)


class DataStore(Observable):
    """Example: Data store with observers."""

    def __init__(self) -> None:
        super().__init__()
        self._data: dict[str, Any] = {}

    def set(self, key: str, value: Any) -> None:
        self._data[key] = value
        self.notify_observers(key, value)

    def get(self, key: str) -> Any:
        return self._data.get(key)


if __name__ == "__main__":
    print("=== Classic Observer ===")
    subject = ConcreteSubject()
    subject.attach(ConcreteObserverA())
    subject.attach(ConcreteObserverB())

    subject.state = 5
    print()
    subject.state = 10

    print("\n=== Event System (Pythonic) ===")
    events = EventSystem()

    def on_login(data: dict) -> None:
        print(f"  Login event: {data['user']} logged in")

    def on_logout(data: dict) -> None:
        print(f"  Logout event: {data['user']} logged out")

    events.subscribe("login", on_login)
    events.subscribe("logout", on_logout)

    events.publish("login", {"user": "Alice"})
    events.publish("logout", {"user": "Alice"})

    print("\n=== Observable Property ===")
    store = DataStore()

    def on_data_change(key: str, value: Any) -> None:
        print(f"  Data changed: {key} = {value}")

    store.add_observer(on_data_change)
    store.set("config", {"theme": "dark"})
    store.set("user", "Bob")
