# Python Design Patterns

A comprehensive collection of GoF (Gang of Four) design patterns implemented in Python with theory, code examples, and practical use cases.

## Project Structure

```
design_patterns/
├── creational/           # Object creation patterns
│   ├── singleton.py     # Single instance
│   ├── factory.py       # Factory method
│   ├── abstract_factory.py  # Abstract factory
│   ├── builder.py       # Builder pattern
│   └── prototype.py    # Prototype/cloning
├── structural/          # Object composition patterns
│   ├── adapter.py       # Interface adapter
│   ├── bridge.py        # Abstraction/implementation
│   ├── composite.py    # Tree structures
│   ├── decorator.py    # Dynamic responsibilities
│   ├── facade.py       # Simplified interface
│   ├── flyweight.py    # Shared objects
│   └── proxy.py        # Surrogate objects
├── behavioral/          # Object interaction patterns
│   ├── observer.py     # Event handling
│   ├── strategy.py     # Interchangeable algorithms
│   ├── command.py      # Encapsulated requests
│   ├── state.py        # Object as state machine
│   ├── template_method.py  # Algorithm skeleton
│   ├── chain_of_responsibility.py  # Handler chain
│   ├── iterator.py     # Collection traversal
│   ├── mediator.py     # Centralized communication
│   └── memento.py     # State snapshots
└── tests/              # Test suite
```

## Design Patterns Overview

### Creational Patterns

| Pattern | Purpose | Pythonic Alternative |
|---------|---------|---------------------|
| **Singleton** | Single instance access | Module-level singleton, Borg pattern |
| **Factory Method** | Subclass instantiation | Simple factory with match/case |
| **Abstract Factory** | Family of related objects | Factory classes |
| **Builder** | Complex object construction | Fluent interfaces, dataclasses |
| **Prototype** | Clone existing objects | `copy.copy()`, `copy.deepcopy()` |

### Structural Patterns

| Pattern | Purpose | Pythonic Alternative |
|---------|---------|---------------------|
| **Adapter** | Interface conversion | Duck typing, function wrappers |
| **Bridge** | Abstraction/implementation separation | Composition |
| **Composite** | Tree hierarchies | Recursive structures |
| **Decorator** | Add responsibilities dynamically | `@decorator` syntax |
| **Facade** | Simplified interface | Module functions |
| **Flyweight** | Shared objects | Caching, `__slots__` |
| **Proxy** | Controlled access | `__getattr__`, lazy loading |

### Behavioral Patterns

| Pattern | Purpose | Pythonic Alternative |
|---------|---------|---------------------|
| **Observer** | Event notifications | Callbacks, event systems |
| **Strategy** | Interchangeable algorithms | Function objects |
| **Command** | Encapsulated operations | Callable objects |
| **State** | Object behavior by state | Enum-based state |
| **Template Method** | Algorithm skeleton | Base class with hooks |
| **Chain of Responsibility** | Handler chain | Pipeline functions |
| **Iterator** | Collection traversal | `__iter__`, `__next__`, generators |
| **Mediator** | Centralized communication | Event bus |
| **Memento** | State snapshots | Serialization, copy |

## Running Examples

Each pattern file can be run directly:

```bash
python -m design_patterns.creational.singleton
python -m design_patterns.behavioral.observer
```

## Running Tests

```bash
pytest tests/
```

## Key Takeaways

1. **Pythonic patterns**: Python's dynamic nature often makes classic patterns simpler or unnecessary
2. **Use patterns judiciously**: Don't force patterns where simple code works
3. **Prefer composition over inheritance**: Many patterns work well with composition
4. **Understand the problem first**: Patterns solve specific problems - know when to apply them

## Resources

- Design Patterns: Elements of Reusable Object-Oriented Software (Gang of Four)
- Python Design Patterns: Real Python tutorials
- Head First Design Patterns (O'Reilly)
