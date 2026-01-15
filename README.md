# paste-image-to-file-tool

<p align="center">
  <img src=".github/assets/logo.png" alt="paste-image-to-file-tool logo" width="128">
</p>

[![Python Version](https://img.shields.io/badge/python-3.14+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)
[![Type checked: mypy](https://img.shields.io/badge/type%20checked-mypy-blue.svg)](https://github.com/python/mypy)

A CLI tool that saves clipboard images to numbered PNG files. Copy a screenshot, run the tool, and images are saved as `1.png`, `2.png`, etc.

This tool pairs beautifully with the [gemini-ocr-tool](https://github.com/dnvriend/gemini-ocr-tool) where you can first create bulk screenshots with this tool, then bulk ocr these screenshots to text for postprocessing, eg. if you want to make quizzes with the [markdown-quiz-exporter-tool](https://github.com/dnvriend/markdown-quiz-exporter-tool), but there are many other uses as well.

## Quick Start

```bash
# Install
uv tool install .

# Run (auto mode - polls clipboard for new images)
paste-image-to-file-tool

# Output:
# waiting for paste (auto mode, Ctrl+C to stop)
# writing 1.png
# waiting for paste
# writing 2.png
```

## Features

- Save clipboard images to numbered PNG files (`1.png`, `2.png`, ...)
- Auto mode: polls clipboard, saves on change (default)
- Manual mode: press Enter to save current clipboard (`-m`)
- Multi-level verbosity logging (`-v`/`-vv`/`-vvv`)
- OpenTelemetry observability (traces, metrics, logs)
- Shell completion for bash, zsh, and fish

## Installation

### Prerequisites

- Python 3.14+
- [uv](https://github.com/astral-sh/uv) package manager

### Install from source

```bash
git clone https://github.com/dnvriend/paste-image-to-file-tool.git
cd paste-image-to-file-tool
uv tool install .
```

### Verify installation

```bash
paste-image-to-file-tool --version
```

## Usage

```bash
# Auto mode (default)
paste-image-to-file-tool

# Manual mode - press Enter to save
paste-image-to-file-tool -m

# With verbose logging
paste-image-to-file-tool -v      # INFO level
paste-image-to-file-tool -vv     # DEBUG level

# With telemetry
paste-image-to-file-tool --telemetry

# Show help
paste-image-to-file-tool --help
```

## Documentation

| Topic | Description |
|-------|-------------|
| [Logging](references/logging.md) | Multi-level verbosity and file logging |
| [Telemetry](references/telemetry.md) | OpenTelemetry observability setup |
| [Shell Completion](references/shell-completion.md) | Bash, zsh, and fish completion |
| [Security](references/security.md) | Security scanning tools |
| [Development](references/development.md) | Development setup and commands |

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Run the full pipeline (`make pipeline`)
4. Commit and push your changes
5. Open a Pull Request

## License

MIT License - see [LICENSE](LICENSE) for details.

## Author

**Dennis Vriend** - [@dnvriend](https://github.com/dnvriend)

---

Built with [Typer](https://typer.tiangolo.com/) and [uv](https://github.com/astral-sh/uv)
