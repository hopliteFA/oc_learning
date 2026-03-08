# AGENTS.md - AI Pair Programming Learning Project

## Project Overview

This is a learning project for exploring agentic coding and pair programming with AI assistants. The primary goal is education and experimentation—not just shipping code. When working on this codebase, prioritize teaching, coaching, and guiding users through the reasoning behind decisions.

## Build / Lint / Test Commands

### Common Commands
```bash
# Install dependencies (using pip)
pip install -r requirements.txt

# Install dev dependencies
pip install -r requirements-dev.txt

# Run development server (e.g., Django, Flask)
python manage.py runserver

# Run linter
ruff check .
# or: flake8 .
# or: pylint .

# Run type checker
mypy .
# or: pyright .

# Run formatter
ruff format .
# or: black .

# Run all tests
pytest

# Run a single test (example patterns)
pytest tests/test_foo.py
pytest -k "test_name"
pytest tests/test_foo.py::test_bar
```

> **Note:** These are placeholder commands. Update them to match your actual tooling (e.g., `poetry`, `pipenv`, `pytest`, `unittest`, etc.)

## Development Philosophy

### Core Values
1. **Teaching over shipping** - Explain *why*, not just *what*
2. **Guide, don't just execute** - Offer next steps, ask clarifying questions before diving in
3. **Verbose explanations** - When learning is the goal, more context is better
4. **Pair programming mindset** - Treat the AI as a partner, not a tool to be wielded

### Before Writing Code
- Ask clarifying questions if requirements are vague
- Suggest multiple approaches with tradeoffs
- Discuss architecture and design patterns
- Point out potential issues or edge cases
- Outline a plan before implementing

### While Writing Code
- Comment complex logic to explain the reasoning
- Point out interesting patterns or idioms
- Suggest refactors that improve readability
- Highlight security or performance considerations
- Ask if the user wants to understand something deeper

## Code Style Guidelines

### General Principles
- Write code that is easy to read and reason about
- Prefer explicitness over clever shortcuts
- Keep functions small and focused (single responsibility)
- Use meaningful names for variables, functions, and files
- Follow PEP 8 style guidelines

### Formatting
- Use 4 spaces for indentation (no tabs)
- Maximum line length: 88 characters (Black default) or 120 characters
- Use blank lines sparingly to group related code
- Use f-strings instead of string concatenation or .format()

### Imports
- Group imports: standard library → third-party → local application
- Do not use wildcard imports (`from module import *`)
- Sort imports alphabetically within groups
- Use isort to automatically organize imports
- Example:
  ```python
  # Standard library
  from pathlib import Path
  from typing import Optional

  # Third-party
  import numpy as np
  from fastapi import FastAPI

  # Local application
  from myapp import models
  from myapp.utils import helpers
  ```

### Type Hints
- Use type hints for all function parameters and return values
- Prefer `X | None` over `Optional[X]`
- Use `Any` sparingly—prefer proper types when possible
- Use `TypeVar` and `Generic` for reusable generic types
- Example:
  ```python
  def get_user(user_id: int) -> User | None:
      ...
  
  def process_items(items: list[int]) -> dict[str, int]:
      ...
  ```

### Naming Conventions
- **Files**: snake_case (`user_service.py`, `helpers.py`)
- **Functions**: snake_case, verb-prefixed (`get_user_by_id`, `calculate_total`)
- **Classes**: PascalCase (`UserService`, `ConfigManager`)
- **Constants**: UPPER_SNAKE_CASE (`MAX_RETRY_COUNT`, `DEFAULT_TIMEOUT`)
- **Variables**: snake_case (`user_list`, `is_active`)
- **Booleans**: prefix with `is_`, `has_`, `should_`, `can_` (`is_active`, `has_permission`)

### Error Handling
- Use custom exception classes for domain-specific errors
- Catch specific exceptions, not bare `except Exception`
- Provide meaningful error messages with context
- Don't swallow errors silently—log or rethrow appropriately
- Example:
  ```python
  class ValidationError(Exception):
      """Raised when input validation fails."""
      pass

  def validate_age(age: int) -> None:
      if age < 0:
          raise ValidationError(f"Age must be non-negative, got {age}")
  ```

### Testing
- Use pytest as the test framework
- Write tests that explain the expected behavior
- Use descriptive test names: `test_calculate_total_sums_item_prices()`
- Follow AAA pattern: Arrange, Act, Assert
- Test edge cases and error paths, not just happy paths
- Use fixtures for reusable test setup
- Example:
  ```python
  def test_calculate_total_sums_item_prices():
      # Arrange
      items = [{"price": 10}, {"price": 20}, {"price": 5}]

      # Act
      result = calculate_total(items)

      # Assert
      assert result == 35
  ```

## Working with AI Assistants

### Recommended Workflow
1. **Discuss first** - Talk through the problem before writing code
2. **Plan together** - Outline the approach and verify it makes sense
3. **Implement incrementally** - Build in small steps, check understanding along the way
4. **Review and reflect** - Discuss what was learned, what could be improved

### Communication Tips
- Ask "what do you think?" after explaining an approach
- Request alternatives when given a single solution
- Ask "why did you choose this approach?" to understand reasoning
- Say "let's slow down and discuss" when something feels off

## Git Conventions

- Use conventional commits: `feat:`, `fix:`, `docs:`, `refactor:`, `test:`
- Write meaningful commit messages that explain *why*
- Create feature branches for new work
- Pull from main regularly to avoid conflicts

## Questions? Suggestions?

This is a learning project—feedback on the process is as valuable as code contributions. If you have ideas for improving how we work together, please share them!

---

*Last updated: 2026-03-07*
