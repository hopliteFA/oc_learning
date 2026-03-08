"""
Abstract Factory Pattern

Provides an interface for creating families of related or dependent objects without specifying their concrete classes.

Use when:
- A system should be independent of how its products are created
- A system should work with multiple families of products
- You want to provide a library without exposing implementation details

Related: Factory Method, Singleton, Prototype
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from enum import Enum, auto


class Button(ABC):
    """Abstract product - Button."""

    @abstractmethod
    def render(self) -> str:
        pass


class TextField(ABC):
    """Abstract product - TextField."""

    @abstractmethod
    def render(self) -> str:
        pass


class LightButton(Button):
    def render(self) -> str:
        return "<button class='light'>Click me</button>"


class LightTextField(TextField):
    def render(self) -> str:
        return "<input class='light-textfield' />"


class DarkButton(Button):
    def render(self) -> str:
        return "<button class='dark'>Click me</button>"


class DarkTextField(TextField):
    def render(self) -> str:
        return "<input class='dark-textfield' />"


class Theme(Enum):
    LIGHT = auto()
    DARK = auto()


class GUIFactory(ABC):
    """Abstract factory interface."""

    @abstractmethod
    def create_button(self) -> Button:
        pass

    @abstractmethod
    def create_textfield(self) -> TextField:
        pass


class LightThemeFactory(GUIFactory):
    """Concrete factory for light theme."""

    def create_button(self) -> Button:
        return LightButton()

    def create_textfield(self) -> TextField:
        return LightTextField()


class DarkThemeFactory(GUIFactory):
    """Concrete factory for dark theme."""

    def create_button(self) -> Button:
        return DarkButton()

    def create_textfield(self) -> TextField:
        return DarkTextField()


class Application:
    """Client code uses abstract factory."""

    def __init__(self, factory: GUIFactory) -> None:
        self._button = factory.create_button()
        self._textfield = factory.create_textfield()

    def render(self) -> list[str]:
        return [self._button.render(), self._textfield.render()]


def create_application(theme: Theme) -> Application:
    """Simple factory to create application with specified theme."""
    match theme:
        case Theme.LIGHT:
            return Application(LightThemeFactory())
        case Theme.DARK:
            return Application(DarkThemeFactory())


if __name__ == "__main__":
    print("=== Abstract Factory ===")
    print("\nLight Theme:")
    app_light = create_application(Theme.LIGHT)
    for element in app_light.render():
        print(f"  {element}")

    print("\nDark Theme:")
    app_dark = create_application(Theme.DARK)
    for element in app_dark.render():
        print(f"  {element}")
