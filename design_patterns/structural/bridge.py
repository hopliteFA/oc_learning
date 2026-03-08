"""
Bridge Pattern

Decouples an abstraction from its implementation so that the two can vary independently.

Use when:
- You want to avoid permanent binding between abstraction and implementation
- Both the abstractions and implementations should be extensible
- Changes in implementation shouldn't affect clients
- You want to hide implementation details from clients

Pythonic: Uses composition and can leverage protocols for interface definition
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class Device(ABC):
    """Implementation interface - defines methods for all devices."""

    @abstractmethod
    def is_enabled(self) -> bool:
        pass

    @abstractmethod
    def enable(self) -> None:
        pass

    @abstractmethod
    def disable(self) -> None:
        pass

    @abstractmethod
    def get_volume(self) -> int:
        pass

    @abstractmethod
    def set_volume(self, percent: int) -> None:
        pass


class TV(Device):
    def __init__(self) -> None:
        self._on = False
        self._volume = 30

    def is_enabled(self) -> bool:
        return self._on

    def enable(self) -> None:
        self._on = True

    def disable(self) -> None:
        self._on = False

    def get_volume(self) -> int:
        return self._volume

    def set_volume(self, percent: int) -> None:
        self._volume = percent


class Radio(Device):
    def __init__(self) -> None:
        self._on = False
        self._volume = 20

    def is_enabled(self) -> bool:
        return self._on

    def enable(self) -> None:
        self._on = True

    def disable(self) -> None:
        self._on = False

    def get_volume(self) -> int:
        return self._volume

    def set_volume(self, percent: int) -> None:
        self._volume = percent


class RemoteControl:
    """Abstraction - defines the interface for the control."""

    def __init__(self, device: Device) -> None:
        self._device = device

    def toggle_power(self) -> None:
        if self._device.is_enabled():
            self._device.disable()
        else:
            self._device.enable()

    def volume_down(self) -> None:
        self._device.set_volume(self._device.get_volume() - 10)

    def volume_up(self) -> None:
        self._device.set_volume(self._device.get_volume() + 10)


class AdvancedRemote(RemoteControl):
    """Refined abstraction with additional features."""

    def mute(self) -> None:
        self._device.set_volume(0)

    def get_status(self) -> str:
        state = "ON" if self._device.is_enabled() else "OFF"
        return f"Device: {state}, Volume: {self._device.get_volume()}%"


if __name__ == "__main__":
    print("=== Bridge Pattern ===")
    tv = TV()
    remote = RemoteControl(tv)

    print(f"Initial volume: {tv.get_volume()}")
    remote.toggle_power()
    print(f"After toggle: enabled={tv.is_enabled()}")
    remote.volume_up()
    print(f"After volume up: {tv.get_volume()}")

    print("\n=== Different Implementation ===")
    radio = Radio()
    advanced = AdvancedRemote(radio)

    advanced.toggle_power()
    advanced.volume_up()
    print(f"Radio status: {advanced.get_status()}")
    advanced.mute()
    print(f"After mute: {advanced.get_status()}")
