# concat-glob-tool

<div align="center">
  <img src=".github/assets/logo-web.png" alt="concat-glob-tool logo" width="200"/>
  <p><em>Concatenate files with intelligent separators</em></p>
</div>

[![Python Version](https://img.shields.io/badge/python-3.14+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)
[![Type checked: mypy](https://img.shields.io/badge/type%20checked-mypy-blue.svg)](https://github.com/python/mypy)
[![AI Generated](https://img.shields.io/badge/AI-Generated-blueviolet.svg)](https://www.anthropic.com/claude)
[![Built with Claude Code](https://img.shields.io/badge/Built_with-Claude_Code-5A67D8.svg)](https://www.anthropic.com/claude/code)

A CLI tool that concatenates files matching glob patterns with intelligent separators and agent-friendly design.

## Table of Contents

- [About](#about)
- [Use Cases](#use-cases)
- [Features](#features)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Library Usage](#library-usage)
- [Multi-Level Verbosity Logging](#multi-level-verbosity-logging)
- [Shell Completion](#shell-completion)
- [Development](#development)
- [Testing](#testing)
- [Security](#security)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)

## About

`concat-glob-tool` is a CLI-first utility that concatenates multiple files into a single output file with intelligent separators. Built with modern Python tooling and designed for both human use and AI agent integration.

### What is concat-glob-tool?

`concat-glob-tool` provides a simple yet powerful way to combine multiple files into a single file with clear separators between each file. It's particularly useful for:

- Creating context files for Large Language Models (LLMs)
- Combining source code for documentation or analysis
- Aggregating log files or configuration files
- Building single-file distributions

### Why CLI-First?

This tool follows a CLI-first design philosophy, making it:

- **🤖 Agent-Friendly**: Designed for AI agents (Claude Code) with structured commands, clear error messages, and working examples in help text
- **🔗 Composable**: JSON output to stdout, logs to stderr for easy piping and integration with automation tools
- **🧱 Reusable**: Commands serve as building blocks for Claude Code skills, MCP servers, shell scripts, or custom workflows
- **✅ Reliable**: Type-safe with comprehensive testing ensures predictable behavior in automated systems
- **📚 Self-Documenting**: Rich help messages guide both humans and agents through usage patterns
- **🔧 Maintainable**: Modular architecture makes it easy to extend, debug, and evolve

### Dual-Mode Operation

- **CLI Mode**: Use as a standalone command-line tool with all features
- **Library Mode**: Import core functions for programmatic integration in Python scripts

## Use Cases

- 📚 **LLM Context Generation**: Combine multiple source files into a single context file for feeding to Large Language Models
- 💻 **Code Documentation**: Aggregate source code files for documentation or code review
- 🔍 **Log Analysis**: Merge multiple log files with clear file separators for easier analysis
- 📦 **Single-File Distribution**: Create self-contained bundles of configuration or template files
- 🎯 **RAG Preparation**: Prepare documents for Retrieval-Augmented Generation systems
- 🤖 **Agent Integration**: Build reusable file processing pipelines for AI automation workflows

## Features

- 🎯 **Glob Pattern Matching**: Support for multiple glob patterns including recursive patterns (`**/*.py`)
- 📥 **Stdin Support**: Read file paths from stdin for integration with other tools (e.g., `find`)
- 🔀 **Intelligent Separators**: Files are separated with headers including the filename
- 🔍 **Dry-Run Mode**: Preview operations before execution (enabled by default)
- 💪 **Force Overwrite**: Safely overwrite existing files with explicit flag
- 🎨 **Custom Separators**: Configurable separator text between files
- ✅ Type-safe with mypy strict mode
- ✅ Linted with ruff
- ✅ Tested with pytest
- 📊 Multi-level verbosity logging (-v/-vv/-vvv)
- 🐚 Shell completion for bash, zsh, and fish
- 🔒 Security scanning with bandit, pip-audit, and gitleaks
- ✅ Modern Python tooling (uv, mise, click)
- 📦 Dual-mode: CLI tool + importable Python library

## Installation

### Prerequisites

- Python 3.14 or higher
- [uv](https://github.com/astral-sh/uv) package manager

### Install from source

```bash
# Clone the repository
git clone https://github.com/dnvriend/concat-glob-tool.git
cd concat-glob-tool

# Install globally with uv
uv tool install .
```

### Install with mise (recommended for development)

```bash
cd concat-glob-tool
mise trust
mise install
uv sync
uv tool install .
```

### Verify installation

```bash
concat-glob-tool --version
```

## Configuration

No configuration files are required. All settings are controlled via command-line flags.

### Environment Variable Expansion

Glob patterns support:
- **Home directory expansion**: `~` expands to your home directory
- **Environment variables**: `$VAR` or `${VAR}` expand to environment variable values
- **Relative paths**: Automatically resolved from current working directory

## Usage

### Quick Start

```bash
# Preview concatenation (dry-run mode, default)
concat-glob-tool '*.py' --output-file result.txt

# Execute concatenation
concat-glob-tool '*.py' --output-file result.txt --no-dry-run

# Multiple patterns
concat-glob-tool '*.py' '*.md' -o combined.txt --no-dry-run

# Recursive patterns
concat-glob-tool 'src/**/*.py' -o all-code.txt --no-dry-run
```

### Complete CLI Reference

```bash
concat-glob-tool [PATTERNS...] --output-file FILE [OPTIONS]
concat-glob-tool --stdin --output-file FILE [OPTIONS]
```

#### Arguments

- `PATTERNS...` - One or more glob patterns (e.g., `*.py`, `src/**/*.md`)

#### Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--output-file` | `-o` | Output file path (required) | - |
| `--stdin` | `-s` | Read file paths from stdin | False |
| `--separator` | - | Separator text between files | `---` |
| `--dry-run` | `-n` | Preview without writing | True |
| `--no-dry-run` | - | Execute the concatenation | False |
| `--force` | `-f` | Overwrite existing output file | False |
| `--verbose` | `-v` | Enable verbose output (repeatable) | 0 |
| `--version` | - | Show version | - |
| `--help` | - | Show help message | - |

### Examples

#### Basic Concatenation

```bash
# Concatenate all Python files in current directory
concat-glob-tool '*.py' -o output.txt --no-dry-run

# Concatenate multiple file types
concat-glob-tool '*.py' '*.md' '*.txt' -o combined.txt --no-dry-run
```

#### Recursive Patterns

```bash
# All Python files in src/ and subdirectories
concat-glob-tool 'src/**/*.py' -o all-code.txt --no-dry-run

# Multiple recursive patterns
concat-glob-tool 'src/**/*.py' 'tests/**/*.py' -o codebase.txt --no-dry-run
```

#### Stdin Integration

```bash
# Use find to locate files
find . -name '*.py' -type f | concat-glob-tool --stdin -o output.txt --no-dry-run

# Use fd (faster find alternative)
fd -e py | concat-glob-tool --stdin -o output.txt --no-dry-run

# Filter with grep
find . -name '*.py' | grep -v test | concat-glob-tool --stdin -o output.txt --no-dry-run
```

#### Custom Separators

```bash
# Custom separator text
concat-glob-tool '*.py' -o output.txt --separator '====' --no-dry-run

# Simple separator
concat-glob-tool '*.py' -o output.txt --separator '---' --no-dry-run
```

#### Dry-Run and Force

```bash
# Preview without writing (default)
concat-glob-tool '*.py' -o output.txt

# Preview with verbose output
concat-glob-tool '*.py' -o output.txt -v

# Execute concatenation
concat-glob-tool '*.py' -o output.txt --no-dry-run

# Overwrite existing file
concat-glob-tool '*.py' -o existing.txt --force --no-dry-run
```

#### LLM Context Generation

```bash
# Create context file for Claude Code
concat-glob-tool 'src/**/*.py' 'tests/**/*.py' '*.md' \
    -o llm-context.txt \
    --separator '---' \
    --no-dry-run

# Create documentation bundle
concat-glob-tool 'docs/**/*.md' 'README.md' 'CLAUDE.md' \
    -o full-docs.txt \
    --no-dry-run
```

### Output Format

Files are concatenated with this separator format between each file (except before the first file):

```
---
# /path/to/file.py
---
[file contents]
```

The separator includes:
- Blank line before separator
- Separator line (`---` by default)
- Comment line with full file path
- Separator line
- Blank line before file contents

### Error Handling

The tool provides clear error messages with solutions:

```bash
# No matches
$ concat-glob-tool '*.nonexistent' -o out.txt --no-dry-run
Error: No files matched the patterns: *.nonexistent

Solution: Verify glob patterns are correct. Examples:
  - '*.py' for Python files in current directory
  - '**/*.py' for Python files recursively

# Output exists
$ concat-glob-tool '*.py' -o existing.txt --no-dry-run
Error: Output file already exists: existing.txt

Solution: Use --force to overwrite or choose a different output file.

# Invalid stdin usage
$ concat-glob-tool '*.py' --stdin -o out.txt
Error: Cannot use both --stdin and glob patterns.

Solution: Use either --stdin OR provide glob patterns, not both.
```

## Library Usage

`concat-glob-tool` can also be used as a Python library for programmatic integration.

### Installation as Library

```bash
pip install concat-glob-tool
# or
uv add concat-glob-tool
```

### Core API

```python
from concat_glob_tool import (
    expand_glob_patterns,
    concatenate_files,
    format_separator,
    read_paths_from_stdin,
    ConcatError,
    NoMatchesError,
    OutputExistsError,
)
from pathlib import Path

# Expand glob patterns
files = expand_glob_patterns(["*.py", "src/**/*.md"])
print(f"Found {len(files)} files")

# Concatenate files
result = concatenate_files(
    files=files,
    output_file=Path("output.txt"),
    separator="---",
    force=False,
    dry_run=False,
)

print(f"Concatenated {result['files_count']} files")
print(f"Wrote {result['bytes_written']} bytes to {result['output_file']}")
```

### Exception Handling

```python
from pathlib import Path
from concat_glob_tool import (
    concatenate_files,
    expand_glob_patterns,
    NoMatchesError,
    OutputExistsError,
    ConcatError,
)

try:
    # Expand patterns
    files = expand_glob_patterns(["*.py"])

    # Concatenate
    result = concatenate_files(
        files=files,
        output_file=Path("output.txt"),
        force=False,
        dry_run=False,
    )

    print(f"Success: {result}")

except NoMatchesError as e:
    print(f"No files found: {e}")
except OutputExistsError as e:
    print(f"Output exists: {e}")
except ConcatError as e:
    print(f"Concatenation error: {e}")
```

### Custom Separator Formatting

```python
from concat_glob_tool import format_separator

# Format separator with filename
sep = format_separator("myfile.py", "---")
print(sep)
# Output:
# \n---\n# myfile.py\n---\n
```

### Reading from Stdin (Programmatic)

```python
import sys
from concat_glob_tool import read_paths_from_stdin
from pathlib import Path

# Simulate stdin with file paths
sys.stdin = open("file_list.txt", "r")
paths = read_paths_from_stdin()

for path in paths:
    print(f"File: {path}")
```

### Integration Example

```python
#!/usr/bin/env python3
"""Example: Concatenate Python files with custom logic."""

from pathlib import Path
from concat_glob_tool import expand_glob_patterns, concatenate_files

def main():
    # Find all Python files
    files = expand_glob_patterns(["src/**/*.py", "tests/**/*.py"])

    # Filter files (e.g., exclude __init__.py)
    filtered_files = [f for f in files if f.name != "__init__.py"]

    # Concatenate
    result = concatenate_files(
        files=filtered_files,
        output_file=Path("codebase.txt"),
        separator="===",
        force=True,
        dry_run=False,
    )

    print(f"✅ Concatenated {result['files_count']} files")
    print(f"📝 Output: {result['output_file']}")
    print(f"💾 Size: {result['bytes_written']} bytes")

if __name__ == "__main__":
    main()
```

### API Reference

#### `expand_glob_patterns(patterns: list[str]) -> list[Path]`

Expand glob patterns to list of file paths.

**Parameters:**
- `patterns`: List of glob patterns (e.g., `["*.py", "**/*.md"]`)

**Returns:**
- Sorted list of unique file paths

**Raises:**
- `NoMatchesError`: If no files match any patterns

#### `concatenate_files(files, output_file, separator="---", force=False, dry_run=True) -> dict`

Concatenate files to output file with separator.

**Parameters:**
- `files`: List of `Path` objects to concatenate
- `output_file`: Output file path (`Path` object)
- `separator`: Separator text (default: `"---"`)
- `force`: Overwrite existing output file (default: `False`)
- `dry_run`: Preview without writing (default: `True`)

**Returns:**
- Dictionary with keys:
  - `files_count`: Number of files processed
  - `output_file`: Output file path as string
  - `bytes_written`: Total bytes written (0 in dry-run mode)

**Raises:**
- `OutputExistsError`: If output exists and `force=False`

#### `format_separator(filename: str, separator_text: str) -> str`

Format the separator with filename.

**Parameters:**
- `filename`: Name of the file
- `separator_text`: Base separator text

**Returns:**
- Formatted separator string: `\n---\n# FILENAME\n---\n`

#### `read_paths_from_stdin() -> list[Path]`

Read file paths from stdin (one per line).

**Returns:**
- List of file paths

**Raises:**
- `NoMatchesError`: If no valid paths provided
- `ConcatError`: If a path doesn't exist or isn't a file

## Multi-Level Verbosity Logging

The CLI supports progressive verbosity levels for debugging and troubleshooting. All logs output to stderr, keeping stdout clean for data piping.

### Logging Levels

| Flag | Level | Output | Use Case |
|------|-------|--------|----------|
| (none) | WARNING | Errors and warnings only | Production, quiet mode |
| `-v` | INFO | + High-level operations | Normal debugging |
| `-vv` | DEBUG | + Detailed info, full tracebacks | Development, troubleshooting |
| `-vvv` | TRACE | + Library internals | Deep debugging |

### Examples

```bash
# Quiet mode - only errors and warnings
concat-glob-tool

# INFO - see operations and progress
concat-glob-tool -v
# Output:
# [INFO] concat-glob-tool started
# [INFO] concat-glob-tool completed

# DEBUG - see detailed information
concat-glob-tool -vv
# Output:
# [INFO] concat-glob-tool started
# [DEBUG] Running with verbose level: 2
# [INFO] concat-glob-tool completed

# TRACE - see library internals (configure in logging_config.py)
concat-glob-tool -vvv
```

### Customizing Library Logging

To enable DEBUG logging for third-party libraries at TRACE level (-vvv), edit `concat_glob_tool/logging_config.py`:

```python
# Configure dependent library loggers at TRACE level (-vvv)
if verbose_count >= 3:
    logging.getLogger("requests").setLevel(logging.DEBUG)
    logging.getLogger("urllib3").setLevel(logging.DEBUG)
    # Add your project-specific library loggers here
```

## Shell Completion

The CLI provides native shell completion for bash, zsh, and fish shells.

### Supported Shells

| Shell | Version Requirement | Status |
|-------|-------------------|--------|
| **Bash** | ≥ 4.4 | ✅ Supported |
| **Zsh** | Any recent version | ✅ Supported |
| **Fish** | ≥ 3.0 | ✅ Supported |
| **PowerShell** | Any version | ❌ Not Supported |

### Installation

#### Quick Setup (Temporary)

```bash
# Bash - active for current session only
eval "$(concat-glob-tool completion bash)"

# Zsh - active for current session only
eval "$(concat-glob-tool completion zsh)"

# Fish - active for current session only
concat-glob-tool completion fish | source
```

#### Permanent Setup (Recommended)

```bash
# Bash - add to ~/.bashrc
echo 'eval "$(concat-glob-tool completion bash)"' >> ~/.bashrc
source ~/.bashrc

# Zsh - add to ~/.zshrc
echo 'eval "$(concat-glob-tool completion zsh)"' >> ~/.zshrc
source ~/.zshrc

# Fish - save to completions directory
mkdir -p ~/.config/fish/completions
concat-glob-tool completion fish > ~/.config/fish/completions/concat-glob-tool.fish
```

#### File-based Installation (Better Performance)

For better shell startup performance, generate completion scripts to files:

```bash
# Bash
concat-glob-tool completion bash > ~/.concat-glob-tool-complete.bash
echo 'source ~/.concat-glob-tool-complete.bash' >> ~/.bashrc

# Zsh
concat-glob-tool completion zsh > ~/.concat-glob-tool-complete.zsh
echo 'source ~/.concat-glob-tool-complete.zsh' >> ~/.zshrc

# Fish (automatic loading from completions directory)
mkdir -p ~/.config/fish/completions
concat-glob-tool completion fish > ~/.config/fish/completions/concat-glob-tool.fish
```

### Usage

Once installed, completion works automatically:

```bash
# Tab completion for commands
concat-glob-tool <TAB>
# Shows: completion

# Tab completion for options
concat-glob-tool --<TAB>
# Shows: --verbose --version --help

# Tab completion for shell types
concat-glob-tool completion <TAB>
# Shows: bash zsh fish
```

### Getting Help

```bash
# View completion installation instructions
concat-glob-tool completion --help
```

## Development

### Setup Development Environment

```bash
# Clone repository
git clone https://github.com/dnvriend/concat-glob-tool.git
cd concat-glob-tool

# Install dependencies
make install

# Show available commands
make help
```

### Available Make Commands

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
make run ARGS="..."          # Run concat-glob-tool locally
make clean                   # Remove build artifacts
```

### Project Structure

```
concat-glob-tool/
├── concat_glob_tool/    # Main package
│   ├── __init__.py
│   ├── cli.py          # CLI entry point
│   └── utils.py        # Utility functions
├── tests/              # Test suite
│   ├── __init__.py
│   └── test_utils.py
├── pyproject.toml      # Project configuration
├── Makefile            # Development commands
├── README.md           # This file
├── LICENSE             # MIT License
└── CLAUDE.md           # Development documentation
```

## Testing

Run the test suite:

```bash
# Run all tests
make test

# Run tests with verbose output
uv run pytest tests/ -v

# Run specific test file
uv run pytest tests/test_utils.py

# Run with coverage
uv run pytest tests/ --cov=concat_glob_tool
```

## Security

The project includes lightweight security tools providing 80%+ coverage with fast scan times:

### Security Tools

| Tool | Purpose | Speed | Coverage |
|------|---------|-------|----------|
| **bandit** | Python code security linting | ⚡⚡ Fast | SQL injection, hardcoded secrets, unsafe functions |
| **pip-audit** | Dependency vulnerability scanning | ⚡⚡ Fast | Known CVEs in dependencies |
| **gitleaks** | Secret and API key detection | ⚡⚡⚡ Very Fast | Secrets in code and git history |

### Running Security Scans

```bash
# Run all security checks (~5-8 seconds)
make security

# Or run individually
make security-bandit       # Python security linting
make security-pip-audit    # Dependency CVE scanning
make security-gitleaks     # Secret detection
```

### Prerequisites

gitleaks must be installed separately:

```bash
# macOS
brew install gitleaks

# Linux
# See: https://github.com/gitleaks/gitleaks#installation
```

Security checks run automatically in `make check` and `make pipeline`.

### What's Protected

- ✅ AWS credentials (AKIA*, ASIA*, etc.)
- ✅ GitHub tokens (ghp_*, gho_*, etc.)
- ✅ API keys and secrets
- ✅ Private keys
- ✅ Slack tokens
- ✅ 100+ other secret types

## Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run the full pipeline (`make pipeline`)
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

### Code Style

- Follow PEP 8 guidelines
- Use type hints for all functions
- Write docstrings for public functions
- Format code with `ruff`
- Pass all linting and type checks

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

**Dennis Vriend**

- GitHub: [@dnvriend](https://github.com/dnvriend)

## Acknowledgments

- Built with [Click](https://click.palletsprojects.com/) for CLI framework
- Developed with [uv](https://github.com/astral-sh/uv) for fast Python tooling

---

**Generated with AI**

This project was generated using [Claude Code](https://www.anthropic.com/claude/code), an AI-powered development tool by [Anthropic](https://www.anthropic.com/). Claude Code assisted in creating the project structure, implementation, tests, documentation, and development tooling.

Made with ❤️ using Python 3.14
