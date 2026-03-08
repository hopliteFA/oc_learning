"""
Proxy Pattern

Provides a surrogate or placeholder for another object to control access to it.
Different types: remote, virtual, protection, smart reference, caching.

Use when:
- Lazy initialization (virtual proxy)
- Access control (protection proxy)
- Local execution of remote service (remote proxy)
- Logging requests (logging proxy)
- Caching request results (caching proxy)

Pythonic: Can use @property, descriptors, or __getattr__ for dynamic proxying
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class Subject(ABC):
    """Shared interface for RealSubject and Proxy."""

    @abstractmethod
    def request(self) -> str:
        pass


class RealSubject(ABC):
    """The real object that the proxy represents."""

    def request(self) -> str:
        return "RealSubject: Handling request."


class Proxy(Subject):
    """Proxy with access control."""

    def __init__(self, real_subject: RealSubject | None = None) -> None:
        self._real_subject = real_subject
        self._access_level = 0

    def set_access_level(self, level: int) -> None:
        self._access_level = level

    def request(self) -> str:
        if self._access_level >= 1:
            if self._real_subject is None:
                self._real_subject = RealSubject()
            return f"Proxy: Checking access first.\n{self._real_subject.request()}"
        return "Proxy: Access denied."


class VirtualProxy(Subject):
    """
    Virtual Proxy - creates expensive objects on demand.
    Lazy loading example.
    """

    def __init__(self) -> None:
        self._real_subject: RealSubject | None = None

    def request(self) -> str:
        if self._real_subject is None:
            print("  VirtualProxy: Creating expensive RealSubject...")
            self._real_subject = RealSubject()
        return self._real_subject.request()


class CachingProxy(Subject):
    """Caching Proxy - caches results of expensive operations."""

    def __init__(self) -> None:
        self._real_subject = RealSubject()
        self._cache: str | None = None

    def request(self) -> str:
        if self._cache is None:
            print("  CachingProxy: Computing and caching result...")
            self._cache = self._real_subject.request()
        else:
            print("  CachingProxy: Returning cached result")
        return self._cache


class ProtectionProxy:
    """Protection Proxy - uses __getattr__ for dynamic delegation."""

    def __init__(self, protected: Any, access_level: int) -> None:
        self._protected = protected
        self._access_level = access_level

    def __getattr__(self, name: str) -> Any:
        if self._access_level < 1 and name.startswith("_"):
            raise AttributeError("Access denied to protected attribute")
        return getattr(self._protected, name)


class SensitiveData:
    def __init__(self) -> None:
        self._secret = "TOP_SECRET"

    def reveal(self) -> str:
        return self._secret

    def __str__(self) -> str:
        return "SensitiveData()"


if __name__ == "__main__":
    print("=== Protection Proxy ===")
    proxy = Proxy()
    proxy.set_access_level(0)
    print(f"  Level 0: {proxy.request()}")

    proxy.set_access_level(1)
    print(f"  Level 1: {proxy.request()}")

    print("\n=== Virtual Proxy (Lazy Loading) ===")
    virtual = VirtualProxy()
    print("  Before first request:")
    virtual.request()
    print("  After first request:")
    virtual.request()

    print("\n=== Caching Proxy ===")
    caching = CachingProxy()
    caching.request()
    caching.request()

    print("\n=== Dynamic Protection Proxy ===")
    data = SensitiveData()
    protected = ProtectionProxy(data, access_level=0)
    print(f"  Protected data: {protected}")
    try:
        print(f"  Secret: {protected._secret}")
    except AttributeError as e:
        print(f"  Access denied: {e}")
