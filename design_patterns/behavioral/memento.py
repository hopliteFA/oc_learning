"""
Memento Pattern

Without violating encapsulation, captures and externalizes an object's internal state so that the object can be restored to this state later.

Use when:
- You need to save and restore the state of an object
- You want to implement undo/redo functionality
- You need to create snapshots of an object's state
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import datetime
from typing import Any


class Memento(ABC):
    """Memento interface - stores state."""

    @abstractmethod
    def get_state(self) -> dict[str, Any]:
        pass

    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def get_date(self) -> str:
        pass


class ConcreteMemento(Memento):
    """Stores concrete state."""

    def __init__(self, state: dict[str, Any]) -> None:
        self._state = state
        self._date = str(datetime.now())[:19]

    def get_state(self) -> dict[str, Any]:
        return self._state.copy()

    def get_name(self) -> str:
        return f"{self._date}"

    def get_date(self) -> str:
        return self._date


class Originator(ABC):
    """Originator creates mementos and restores state."""

    @abstractmethod
    def save(self) -> Memento:
        pass

    @abstractmethod
    def restore(self, memento: Memento) -> None:
        pass


class TextEditor(Originator):
    """Text editor with undo support."""

    def __init__(self) -> None:
        self._content = ""

    @property
    def content(self) -> str:
        return self._content

    @content.setter
    def content(self, value: str) -> None:
        self._content = value

    def type(self, text: str) -> None:
        self._content += text

    def save(self) -> Memento:
        return ConcreteMemento({"content": self._content})

    def restore(self, memento: Memento) -> None:
        self._content = memento.get_state()["content"]


class Caretaker:
    """Caretaker manages saved mementos."""

    def __init__(self, originator: Originator) -> None:
        self._originator = originator
        self._mementos: list[Memento] = []

    def backup(self) -> None:
        print("  Caretaker: Saving state...")
        self._mementos.append(self._originator.save())

    def undo(self) -> None:
        if not self._mementos:
            return
        memento = self._mementos.pop()
        print(f"  Caretaker: Restoring to {memento.get_name()}")
        self._originator.restore(memento)

    def show_history(self) -> None:
        print("  Caretaker: Here's the list of mementos:")
        for memento in self._mementos:
            print(f"    {memento.get_name()}: {memento.get_state()}")


class GameState:
    """Example: Game save system."""

    def __init__(self, level: int = 1, health: int = 100) -> None:
        self.level = level
        self.health = health

    def __repr__(self) -> str:
        return f"Level {self.level}, Health: {self.health}"


class GameMemento(Memento):
    def __init__(self, state: GameState) -> None:
        self._state = state
        self._date = str(datetime.now())[:19]

    def get_state(self) -> GameState:
        return self._state

    def get_name(self) -> str:
        return f"Save_{self._date.replace(':', '-')}"

    def get_date(self) -> str:
        return self._date


class Game(Originator):
    def __init__(self) -> None:
        self._state = GameState()

    @property
    def state(self) -> GameState:
        return self._state

    def set_state(self, state: GameState) -> None:
        self._state = state

    def save(self) -> Memento:
        return GameMemento(self._state)

    def restore(self, memento: Memento) -> None:
        self._state = memento.get_state()

    def play(self) -> None:
        self._state = GameState(self._state.level + 1, self._state.health - 10)


class GameHistory:
    def __init__(self, game: Game) -> None:
        self._game = game
        self._saves: list[Memento] = []

    def save(self) -> None:
        self._saves.append(self._game.save())

    def load(self, index: int) -> None:
        if 0 <= index < len(self._saves):
            self._game.restore(self._saves[index])

    def show(self) -> None:
        for i, save in enumerate(self._saves):
            print(f"  {i}: {save.get_name()}: {save.get_state()}")


if __name__ == "__main__":
    print("=== Text Editor with Undo ===")
    editor = TextEditor()
    caretaker = Caretaker(editor)

    caretaker.backup()
    editor.type("Hello ")
    caretaker.backup()
    editor.type("World!")
    caretaker.backup()
    editor.type(" How are you?")

    print(f"  Current content: '{editor.content}'")
    caretaker.show_history()

    caretaker.undo()
    print(f"  After undo: '{editor.content}'")

    caretaker.undo()
    caretaker.undo()
    print(f"  After more undo: '{editor.content}'")

    print("\n=== Game Save System ===")
    game = Game()
    history = GameHistory(game)

    print(f"  Starting: {game.state}")
    history.save()

    game.play()
    print(f"  After play: {game.state}")
    history.save()

    game.play()
    print(f"  After play: {game.state}")

    history.show()
    history.load(0)
    print(f"  After load: {game.state}")
