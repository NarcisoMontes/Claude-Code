# Claude-Code

A Python project demonstrating comprehensive test coverage practices.

## Setup

```bash
# Install dependencies
pip install -e ".[dev]"
```

## Running Tests

```bash
# Run tests with coverage
pytest

# Run tests with verbose output
pytest -v

# Generate HTML coverage report
pytest --cov-report=html
```

## Project Structure

```
Claude-Code/
├── src/
│   └── claude_code/       # Source code
├── tests/
│   └── unit/             # Unit tests
├── pytest.ini            # Pytest configuration
├── .coveragerc          # Coverage configuration
└── pyproject.toml       # Project metadata
```

## Coverage Target

This project maintains a minimum of 80% test coverage.
