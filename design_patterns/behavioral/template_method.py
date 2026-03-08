"""
Template Method Pattern

Defines the skeleton of an algorithm in a method, deferring some steps to subclasses.
Template Method lets subclasses redefine certain steps without changing the algorithm structure.

Use when:
- You have an algorithm with invariant parts and parts that vary
- You want to control the extension points in a framework
- You want to factor out common behavior to avoid code duplication
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class DataMiner(ABC):
    """
    Template Method - defines the algorithm skeleton.
    Steps that vary are implemented by subclasses.
    """

    def mine(self, path: str) -> list[dict[str, str]]:
        file = self.open_file(path)
        raw_data = self.extract_data(file)
        data = self.parse_data(raw_data)
        self.send_analysis(data)
        return data

    def open_file(self, path: str) -> str:
        return f"Opened: {path}"

    @abstractmethod
    def extract_data(self, file: str) -> str:
        pass

    @abstractmethod
    def parse_data(self, raw_data: str) -> list[dict[str, str]]:
        pass

    def send_analysis(self, data: list[dict[str, str]]) -> None:
        print(f"  Sending {len(data)} records to analysis")


class CSVDataMiner(DataMiner):
    def extract_data(self, file: str) -> str:
        print(f"  Extracting CSV data from {file}")
        return "name,age\nAlice,30\nBob,25"

    def parse_data(self, raw_data: str) -> list[dict[str, str]]:
        lines = raw_data.strip().split("\n")
        headers = lines[0].split(",")
        result = []
        for line in lines[1:]:
            values = line.split(",")
            result.append(dict(zip(headers, values)))
        return result


class JSONDataMiner(DataMiner):
    def extract_data(self, file: str) -> str:
        print(f"  Extracting JSON data from {file}")
        return '[{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]'

    def parse_data(self, raw_data: str) -> list[dict[str, str]]:
        import json
        return json.loads(raw_data)


class AbstractClass(ABC):
    """Template Method with hooks."""

    def template_method(self) -> None:
        self.base_operation()
        self.required_operation()
        self.hook()

    def base_operation(self) -> None:
        print("  AbstractClass: Doing base operation")

    @abstractmethod
    def required_operation(self) -> None:
        pass

    def hook(self) -> None:
        """Optional hook that subclasses can override."""
        print("  AbstractClass: Default hook")


class ConcreteClassA(AbstractClass):
    def required_operation(self) -> None:
        print("  ConcreteClassA: Required operation")

    def hook(self) -> None:
        print("  ConcreteClassA: Custom hook")


class ConcreteClassB(AbstractClass):
    def required_operation(self) -> None:
        print("  ConcreteClassB: Required operation")


if __name__ == "__main__":
    print("=== Template Method - Data Mining ===")
    csv_miner = CSVDataMiner()
    data = csv_miner.mine("data.csv")
    print(f"  Parsed data: {data}")

    print("\n=== JSON Miner ===")
    json_miner = JSONDataMiner()
    data = json_miner.mine("data.json")
    print(f"  Parsed data: {data}")

    print("\n=== Hooks ===")
    print("Class A:")
    ConcreteClassA().template_method()
    print("\nClass B (uses default hook):")
    ConcreteClassB().template_method()
