"""
Command Pattern

Encapsulates a request as an object, letting you parameterize clients with different requests,
queue or log requests, and support undoable operations.

Use when:
- You want to parameterize objects by the action to perform
- You want to queue, specify, and execute requests at different times
- You need support for undo/redo operations
- You want to support logging and transactional behavior
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class Command(ABC):
    """Command interface."""

    @abstractmethod
    def execute(self) -> Any:
        pass

    @abstractmethod
    def undo(self) -> None:
        pass


class Light:
    """Receiver - knows how to perform operations."""

    def __init__(self) -> None:
        self._is_on = False

    def on(self) -> None:
        self._is_on = True
        print("  Light is ON")

    def off(self) -> None:
        self._is_on = False
        print("  Light is OFF")

    @property
    def is_on(self) -> bool:
        return self._is_on


class LightOnCommand(Command):
    def __init__(self, light: Light) -> None:
        self._light = light

    def execute(self) -> None:
        self._light.on()

    def undo(self) -> None:
        self._light.off()


class LightOffCommand(Command):
    def __init__(self, light: Light) -> None:
        self._light = light

    def execute(self) -> None:
        self._light.off()

    def undo(self) -> None:
        self._light.on()


class RemoteControl:
    """Invoker - stores commands and triggers them."""

    def __init__(self) -> None:
        self._history: list[Command] = []

    def execute_command(self, command: Command) -> None:
        command.execute()
        self._history.append(command)

    def undo_last(self) -> None:
        if self._history:
            command = self._history.pop()
            command.undo()


class MacroCommand(Command):
    """Command that executes a sequence of commands."""

    def __init__(self, commands: list[Command]) -> None:
        self._commands = commands

    def execute(self) -> None:
        for command in self._commands:
            command.execute()

    def undo(self) -> None:
        for command in reversed(self._commands):
            command.undo()


class TextEditor:
    """Example: Text editor with undo support."""

    def __init__(self) -> None:
        self._content = ""
        self._history: list[tuple[Command, str]] = []

    def write(self, text: str) -> None:
        self._content += text

    def delete(self, count: int) -> str:
        deleted = self._content[-count:]
        self._content = self._content[:-count]
        return deleted

    def get_content(self) -> str:
        return self._content


class WriteCommand(Command):
    def __init__(self, editor: TextEditor, text: str) -> None:
        self._editor = editor
        self._text = text

    def execute(self) -> None:
        self._editor.write(self._text)

    def undo(self) -> None:
        self._editor.delete(len(self._text))


class DeleteCommand(Command):
    def __init__(self, editor: TextEditor, count: int) -> None:
        self._editor = editor
        self._count = count
        self._deleted = ""

    def execute(self) -> None:
        self._deleted = self._editor.delete(self._count)

    def undo(self) -> None:
        self._editor.write(self._deleted)


if __name__ == "__main__":
    print("=== Command Pattern ===")
    light = Light()
    remote = RemoteControl()

    remote.execute_command(LightOnCommand(light))
    remote.execute_command(LightOffCommand(light))
    remote.undo_last()

    print("\n=== Macro Command ===")
    commands = [LightOnCommand(light), LightOffCommand(light)]
    macro = MacroCommand(commands)
    macro.execute()
    macro.undo()

    print("\n=== Text Editor with Undo ===")
    editor = TextEditor()
    remote2 = RemoteControl()

    remote2.execute_command(WriteCommand(editor, "Hello "))
    remote2.execute_command(WriteCommand(editor, "World!"))
    print(f"  Content: '{editor.get_content()}'")

    remote2.undo_last()
    print(f"  After undo: '{editor.get_content()}'")

    remote2.undo_last()
    print(f"  After undo: '{editor.get_content()}'")
