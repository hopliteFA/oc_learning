"""
Mediator Pattern

Defines an object that encapsulates how a set of objects interact.
Mediator promotes loose coupling by keeping objects from referring to each other explicitly.

Use when:
- A set of objects communicate in well-defined but complex ways
- You want to customize behavior that's distributed between several objects
- You want to reduce coupling between components
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class Mediator(ABC):
    """Mediator interface."""

    @abstractmethod
    def notify(self, sender: object, event: str) -> None:
        pass


class ConcreteMediator(Mediator):
    """Implements cooperative behavior by coordinating components."""

    def __init__(self, component_a: ComponentA, component_b: ComponentB) -> None:
        self._component_a = component_a
        self._component_b = component_b
        self._component_a.mediator = self
        self._component_b.mediator = self

    def notify(self, sender: object, event: str) -> None:
        if event == "A":
            print("  Mediator: Event A triggered, now reacting on B")
            self._component_b.do_b()
        elif event == "B":
            print("  Mediator: Event B triggered, now reacting on A")
            self._component_a.do_a()


class BaseComponent:
    """Base component with mediator reference."""

    def __init__(self) -> None:
        self._mediator: Mediator | None = None

    @property
    def mediator(self) -> Mediator | None:
        return self._mediator

    @mediator.setter
    def mediator(self, mediator: Mediator) -> None:
        self._mediator = mediator


class ComponentA(BaseComponent):
    def do_a(self) -> None:
        print("  ComponentA does A")

    def do_something(self) -> None:
        print("  ComponentA does something")
        self._mediator.notify(self, "A")


class ComponentB(BaseComponent):
    def do_b(self) -> None:
        print("  ComponentB does B")

    def do_something(self) -> None:
        print("  ComponentB does something")
        self._mediator.notify(self, "B")


class ChatRoom(Mediator):
    """Example: Chat room mediates between users."""

    def __init__(self) -> None:
        self._users: list[User] = []

    def notify(self, sender: object, event: str) -> None:
        if isinstance(sender, User):
            for user in self._users:
                if user != sender:
                    user.receive(event)


class User(BaseComponent):
    def __init__(self, name: str) -> None:
        super().__init__()
        self.name = name

    def send(self, message: str) -> None:
        print(f"  {self.name} sends: {message}")
        self._mediator.notify(self, message)

    def receive(self, message: str) -> None:
        print(f"  {self.name} receives: {message}")


class Dialog(Mediator):
    """Example: Dialog mediates between UI elements."""

    def __init__(self) -> None:
        self._ok_button: Button | None = None
        self._cancel_button: Button | None = None
        self._text_field: TextField | None = None

    def set_ok_button(self, button: Button) -> None:
        self._ok_button = button
        button.mediator = self

    def set_cancel_button(self, button: Button) -> None:
        self._cancel_button = button
        button.mediator = self

    def set_text_field(self, field: TextField) -> None:
        self._text_field = field
        field.mediator = self

    def notify(self, sender: object, event: str) -> None:
        if sender == self._ok_button and event == "click":
            text = self._text_field.get_text() if self._text_field else ""
            print(f"  Dialog: OK clicked with text: '{text}'")
        elif sender == self._cancel_button and event == "click":
            print("  Dialog: Cancel clicked")


class Button(BaseComponent):
    def __init__(self, label: str) -> None:
        self.label = label

    def click(self) -> None:
        self._mediator.notify(self, "click")


class TextField(BaseComponent):
    def __init__(self) -> None:
        self._text = ""

    def set_text(self, text: str) -> None:
        self._text = text

    def get_text(self) -> str:
        return self._text


if __name__ == "__main__":
    print("=== Mediator Pattern ===")
    a = ComponentA()
    b = ComponentB()
    mediator = ConcreteMediator(a, b)

    a.do_something()
    print()
    b.do_something()

    print("\n=== Chat Room ===")
    chat = ChatRoom()
    alice = User("Alice")
    bob = User("Bob")
    alice.mediator = chat
    bob.mediator = chat
    chat._users.extend([alice, bob])

    alice.send("Hello everyone!")

    print("\n=== Dialog ===")
    dialog = Dialog()
    ok_btn = Button("OK")
    cancel_btn = Button("Cancel")
    text_field = TextField()

    dialog.set_ok_button(ok_btn)
    dialog.set_cancel_button(cancel_btn)
    dialog.set_text_field(text_field)

    text_field.set_text("Hello")
    ok_btn.click()
    cancel_btn.click()
