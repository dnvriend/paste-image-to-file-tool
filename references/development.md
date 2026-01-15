# Development

## Setup Development Environment

```bash
# Clone repository
git clone https://github.com/dnvriend/paste-image-to-file-tool.git
cd paste-image-to-file-tool

# Install dependencies
make install

# Show available commands
make help
```

## Available Make Commands

```bash
make install                 # Install dependencies
make format                  # Format code with ruff
make lint                    # Run linting with ruff
make typecheck               # Run type checking with mypy
make test                    # Run tests with pytest
make security-bandit         # Python security linter
make security-pip-audit      # Dependency vulnerability scanner
make security-gitleaks       # Secret/API key detection
make security                # Run all security checks
make check                   # Run all checks (lint, typecheck, test, security)
make pipeline                # Run full pipeline (format, lint, typecheck, test, security, build, install-global)
make build                   # Build package
make run ARGS="..."          # Run paste-image-to-file-tool locally
make clean                   # Remove build artifacts
```

## Project Structure

```
paste-image-to-file-tool/
├── paste_image_to_file_tool/    # Main package
│   ├── __init__.py
│   ├── cli.py              # CLI entry point
│   ├── clipboard.py        # Clipboard watcher (auto/manual modes)
│   ├── completion.py       # Shell completion
│   ├── logging_config.py   # Multi-level verbosity logging
│   ├── telemetry/          # OpenTelemetry observability
│   └── utils.py            # Utility functions
├── tests/                  # Test suite
├── pyproject.toml          # Project configuration
├── Makefile                # Development commands
├── README.md               # User documentation
├── LICENSE                 # MIT License
└── CLAUDE.md               # Development documentation
```

## Testing

```bash
# Run all tests
make test

# Run tests with verbose output
uv run pytest tests/ -v

# Run specific test file
uv run pytest tests/test_utils.py

# Run with coverage
uv run pytest tests/ --cov=paste_image_to_file_tool
```

## Code Style

- Follow PEP 8 guidelines
- Use type hints for all functions
- Write docstrings for public functions
- Format code with `ruff`
- Pass all linting and type checks
