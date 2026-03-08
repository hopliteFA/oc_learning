"""
State Pattern

Allows an object to alter its behavior when its internal state changes.
The object will appear to change its class.

Use when:
- An object's behavior depends on its state, and it must change behavior at runtime
- Operations have large, conditional statements that depend on the object's state
- You want to avoid large if/elif/else blocks
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class State(ABC):
    """State interface."""

    @abstractmethod
    def insert_quarter(self, machine: GumballMachine) -> None:
        pass

    @abstractmethod
    def eject_quarter(self, machine: GumballMachine) -> None:
        pass

    @abstractmethod
    def turn_crank(self, machine: GumballMachine) -> None:
        pass

    @abstractmethod
    def dispense(self, machine: GumballMachine) -> None:
        pass


class NoQuarterState(State):
    def insert_quarter(self, machine: GumballMachine) -> None:
        print("  You inserted a quarter")
        machine.state = machine.has_quarter_state

    def eject_quarter(self, machine: GumballMachine) -> None:
        print("  You haven't inserted a quarter")

    def turn_crank(self, machine: GumballMachine) -> None:
        print("  You turned but there's no quarter")

    def dispense(self, machine: GumballMachine) -> None:
        print("  You need to pay first")


class HasQuarterState(State):
    def insert_quarter(self, machine: GumballMachine) -> None:
        print("  You can't insert another quarter")

    def eject_quarter(self, machine: GumballMachine) -> None:
        print("  Quarter returned")
        machine.state = machine.no_quarter_state

    def turn_crank(self, machine: GumballMachine) -> None:
        print("  You turned the crank")
        machine.state = machine.sold_state

    def dispense(self, machine: GumballMachine) -> None:
        print("  No gumball dispensed")


class SoldState(State):
    def insert_quarter(self, machine: GumballMachine) -> None:
        print("  Please wait, we're already giving you a gumball")

    def eject_quarter(self, machine: GumballMachine) -> None:
        print("  Sorry, you already turned the crank")

    def turn_crank(self, machine: GumballMachine) -> None:
        print("  Turning twice doesn't get you another gumball")

    def dispense(self, machine: GumballMachine) -> None:
        machine.release_ball()
        if machine.count > 0:
            machine.state = machine.no_quarter_state
        else:
            print("  Oops, out of gumballs!")
            machine.state = machine.sold_out_state


class SoldOutState(State):
    def insert_quarter(self, machine: GumballMachine) -> None:
        print("  You can't insert a quarter, the machine is sold out")

    def eject_quarter(self, machine: GumballMachine) -> None:
        print("  You haven't inserted a quarter")

    def turn_crank(self, machine: GumballMachine) -> None:
        print("  You turned, but there are no gumballs")

    def dispense(self, machine: GumballMachine) -> None:
        print("  Nothing to dispense")


class GumballMachine:
    """Context - maintains instance of concrete state."""

    def __init__(self, count: int) -> None:
        self.no_quarter_state = NoQuarterState()
        self.has_quarter_state = HasQuarterState()
        self.sold_state = SoldState()
        self.sold_out_state = SoldOutState()
        self.count = count

        if count > 0:
            self.state = self.no_quarter_state
        else:
            self.state = self.sold_out_state

    def insert_quarter(self) -> None:
        self.state.insert_quarter(self)

    def eject_quarter(self) -> None:
        self.state.eject_quarter(self)

    def turn_crank(self) -> None:
        self.state.turn_crank(self)
        self.state.dispense(self)

    def release_ball(self) -> None:
        print(f"  A gumball comes rolling out (remaining: {self.count - 1})")
        self.count -= 1


class TCPState(ABC):
    """Example: TCP connection states."""

    @abstractmethod
    def open(self, connection: TCPConnection) -> None:
        pass

    @abstractmethod
    def close(self, connection: TCPConnection) -> None:
        pass

    @abstractmethod
    def send(self, connection: TCPConnection, data: str) -> None:
        pass


class TCPEstablished(TCPState):
    def open(self, connection: TCPConnection) -> None:
        print("  Connection already open")

    def close(self, connection: TCPConnection) -> None:
        print("  Closing connection")
        connection.state = connection.closed_state

    def send(self, connection: TCPConnection, data: str) -> None:
        print(f"  Sending: {data}")


class TCPClosed(TCPState):
    def open(self, connection: TCPConnection) -> None:
        print("  Opening connection")
        connection.state = connection.established_state

    def close(self, connection: TCPConnection) -> None:
        print("  Connection already closed")

    def send(self, connection: TCPConnection, data: str) -> None:
        print("  Can't send, connection is closed")


class TCPConnection:
    def __init__(self) -> None:
        self.established_state = TCPEstablished()
        self.closed_state = TCPClosed()
        self.state = self.closed_state

    def open(self) -> None:
        self.state.open(self)

    def close(self) -> None:
        self.state.close(self)

    def send(self, data: str) -> None:
        self.state.send(self, data)


if __name__ == "__main__":
    print("=== Gumball Machine ===")
    machine = GumballMachine(2)

    machine.insert_quarter()
    machine.turn_crank()

    machine.insert_quarter()
    machine.turn_crank()

    print("\n=== TCP Connection ===")
    conn = TCPConnection()
    conn.send("Hello")
    conn.open()
    conn.send("Hello")
    conn.close()
    conn.send("Hello")
