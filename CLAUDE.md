# concat-glob-tool - Developer Guide

## Overview

`concat-glob-tool` is a CLI-first utility that concatenates files matching glob patterns with intelligent separators. Built with Python 3.14+, uv, mise, and Click with a focus on agent-friendly design and dual-mode operation (CLI + library).

## Architecture

```
concat-glob-tool/
├── concat_glob_tool/
│   ├── __init__.py          # Public API exports for library usage
│   ├── cli.py              # CLI entry point with Click
│   ├── core.py             # Core concatenation logic (importable)
│   ├── completion.py       # Shell completion command
│   ├── logging_config.py   # Multi-level verbosity logging
│   └── utils.py            # Shared utilities
├── tests/
│   ├── __init__.py
│   ├── test_core.py        # Core logic tests
│   └── test_utils.py       # Utility tests
├── pyproject.toml          # Project configuration
├── README.md               # User documentation
├── CLAUDE.md               # This file
├── Makefile                # Development commands
├── LICENSE                 # MIT License
├── .mise.toml              # mise configuration
├── .gitleaks.toml          # Gitleaks configuration
└── .gitignore
```

## Key Design Principles

### Separation of Concerns

- **core.py**: Contains all business logic, independent of CLI
- **cli.py**: Thin wrapper around core functions with Click decorators
- **Exception-Based Errors**: Core raises exceptions, CLI formats and exits
- **Importable Library**: Public API exposed via `__init__.py`

### CLI-First Philosophy

- **Agent-Friendly**: Structured commands with working examples in help text
- **Composable**: Logs to stderr, data to stdout
- **Dry-Run by Default**: Preview mode prevents accidents
- **Clear Error Messages**: Every error includes a "Solution:" with examples

### Type Safety

- Strict mypy checking with `disallow_untyped_defs=true`
- Type hints for all functions
- Modern Python syntax (`list[str]` over `List[str]`)

### Agent-Friendly CLI Help Pattern

This project implements "Self-Documenting CLI with Inline Examples" following best practices for AI agent integration:

**Implementation Pattern:**
```python
@click.command()
def my_command():
    """Brief description of what the command does.

    Longer description if needed explaining behavior and key features.

    \b
    Examples:

    \b
        # Basic usage
        concat-glob-tool '*.py' -o output.txt --no-dry-run

    \b
        # With multiple options
        concat-glob-tool '*.py' '*.md' \\
            -o combined.txt \\
            --separator '===' \\
            --no-dry-run

    \b
    Output Format:
        Returns files with separator format:
        ---
        # /path/to/file.py
        ---
        [file contents]
    """
    pass
```

**Key Elements:**
1. **`\b` Formatting Markers**: Preserve formatting, prevent Click from reformatting
2. **Progressive Complexity**: Examples progress from simple to complex use cases
3. **Inline Comments**: `# comment` lines explain the use case
4. **Line Continuation**: Use `\\` for multi-line commands (agent-friendly)
5. **Output Format Section**: Show expected structure
6. **Working Examples**: Copy-pasteable commands that actually work

**Benefits for Agents:**
- **Self-Correction**: When commands fail, agents can reference help text examples
- **Feature Discovery**: Agents learn all available options from examples
- **Progressive Complexity**: Simple examples for quick tasks, complex for advanced needs
- **Reusable Patterns**: Agents can adapt examples to similar use cases

**Error Messages Pattern:**
All error messages follow this structure:
```python
raise CustomError(
    f"Description of the problem\n\n"
    "Solution: Step-by-step fix with examples\n"
    "  - Example command 1\n"
    "  - Example command 2"
)
```

This makes CLIs accessible to both humans and AI agents, enabling reliable ReAct loops and self-recovery.

## Development Commands

### Quick Start

```bash
# Install dependencies
make install

# Run full pipeline
make pipeline
```

### Quality Checks

```bash
make format      # Auto-format with ruff
make lint        # Lint with ruff
make typecheck   # Type check with mypy (strict)
make test        # Run pytest suite
make check       # Run all checks (lint + typecheck + test + security)
```

### Security Scanning

```bash
make security-bandit       # Python security linter
make security-pip-audit    # Dependency CVE scanner
make security-gitleaks     # Secret detection
make security              # Run all security checks
```

### Build & Install

```bash
make clean                 # Remove build artifacts
make build                 # Build wheel package
make install-global        # Install globally with uv tool
make pipeline              # Full workflow: format, check, build, install
```

## CLI Commands

### Main Command

```bash
concat-glob-tool [PATTERNS...] --output-file FILE [OPTIONS]
concat-glob-tool --stdin --output-file FILE [OPTIONS]
```

**Arguments:**
- `PATTERNS...` - Positional glob patterns (e.g., `*.py`, `src/**/*.md`)

**Options:**
- `-o, --output-file FILE` - Output file path (required)
- `-s, --stdin` - Read file paths from stdin instead of patterns
- `--separator TEXT` - Separator text between files (default: `---`)
- `-n, --dry-run` - Preview without writing (enabled by default)
- `--no-dry-run` - Execute the concatenation
- `-f, --force` - Overwrite existing output file
- `-v, --verbose` - Multi-level verbosity (repeatable: -v, -vv, -vvv)
- `--version` - Show version
- `--help` - Show help with examples

### Examples

```bash
# Preview concatenation (dry-run)
concat-glob-tool '*.py' -o output.txt

# Execute concatenation
concat-glob-tool '*.py' -o output.txt --no-dry-run

# Multiple patterns
concat-glob-tool '*.py' '*.md' -o combined.txt --no-dry-run

# Recursive patterns
concat-glob-tool 'src/**/*.py' -o all-code.txt --no-dry-run

# Stdin integration
find . -name '*.py' | concat-glob-tool --stdin -o output.txt --no-dry-run

# Custom separator
concat-glob-tool '*.py' -o output.txt --separator '===' --no-dry-run

# Force overwrite
concat-glob-tool '*.py' -o existing.txt --force --no-dry-run

# Verbose output
concat-glob-tool '*.py' -o output.txt -vv --no-dry-run
```

## Library Usage

### Import Public API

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
```

### Core Functions

```python
from pathlib import Path
from concat_glob_tool import expand_glob_patterns, concatenate_files

# Expand glob patterns
files = expand_glob_patterns(["*.py", "src/**/*.md"])

# Concatenate files
result = concatenate_files(
    files=files,
    output_file=Path("output.txt"),
    separator="---",
    force=False,
    dry_run=False,
)

print(f"Concatenated {result['files_count']} files")
print(f"Wrote {result['bytes_written']} bytes")
```

### Exception Handling

All core functions raise descriptive exceptions with solutions:

```python
try:
    files = expand_glob_patterns(["*.nonexistent"])
except NoMatchesError as e:
    # e contains: error description + "Solution: ..." with examples
    print(e)
```

## Code Standards

### Module Docstrings

Every `.py` file must have:

```python
"""Module description.

Note: This code was generated with assistance from AI coding tools
and has been reviewed and tested by a human.
"""
```

### Function Docstrings

```python
def my_function(param: str) -> dict[str, int]:
    """Brief description.

    Args:
        param: Parameter description

    Returns:
        Return value description

    Raises:
        ExceptionType: When this exception is raised
    """
    pass
```

### Type Hints

- Required for all functions
- Use modern syntax: `list[str]` not `List[str]`
- Use `Path` from `pathlib` for file paths
- Strict mypy compliance

### CLI Help Documentation

All CLI commands must follow the Agent-Friendly CLI Help pattern (see "Agent-Friendly CLI Help Pattern" section):

**Required Elements:**
1. Brief description at top
2. `\b` markers before example blocks
3. `# comment` lines explaining each example
4. Progressive complexity (simple → complex)
5. `\\` for line continuation
6. Output Format section showing expected results

**Example Structure:**
```python
@click.command()
def command():
    """Brief description.

    \b
    Examples:

    \b
        # Basic usage
        tool-name command arg

    \b
        # Advanced usage
        tool-name command arg \\
            --flag value

    \b
    Output Format:
        Expected result structure
    """
```

### Error Messages

All error messages must include:
1. Clear description of the problem
2. "Solution:" header
3. Working CLI examples showing how to fix

Example:

```python
raise NoMatchesError(
    f"No files matched the patterns: {', '.join(patterns)}\n\n"
    "Solution: Verify glob patterns are correct. Examples:\n"
    "  - '*.py' for Python files in current directory\n"
    "  - '**/*.py' for Python files recursively\n"
)
```

## Testing

### Run Tests

```bash
# All tests
make test

# Specific test file
uv run pytest tests/test_core.py -v

# With coverage
uv run pytest tests/ --cov=concat_glob_tool
```

### Test Structure

- `tests/test_core.py` - Tests for core concatenation logic
- `tests/test_utils.py` - Tests for utility functions
- Use `tmp_path` fixture for file operations
- Test both success and error cases
- Verify error messages include solutions

## Important Notes

### Dependencies

- **click** - CLI framework (https://click.palletsprojects.com/)
- **Python 3.14+** - Modern Python features required
- **uv** - Fast Python package manager (https://github.com/astral-sh/uv)
- **mise** - Runtime version manager (https://mise.jdx.dev/)

### Separator Format

Files are separated with:

```
\n---\n# /path/to/file.py\n---\n
```

Where:
- `\n` = blank line before separator
- `---` = separator line (configurable)
- `# /path/to/file.py` = comment with full path
- `---` = separator line
- `\n` = blank line before file contents

### Dry-Run Mode

- **Default**: Enabled (`--dry-run`)
- **Disable**: Use `--no-dry-run` flag
- **Purpose**: Prevent accidental overwrites
- **Agent-Friendly**: Agents can preview before executing

### Version Synchronization

Keep version consistent across:
1. `pyproject.toml` - `[project] version = "0.1.0"`
2. `cli.py` - `@click.version_option(version="0.1.0")`
3. `__init__.py` - `__version__ = "0.1.0"`

## Multi-Level Verbosity Logging

### Implementation

1. **logging_config.py** - Centralized logging
   - `setup_logging(verbose_count)` - Configure based on -v count
   - `get_logger(name)` - Get logger for module

2. **CLI Integration** - First line in command
   ```python
   from concat_glob_tool.logging_config import get_logger, setup_logging

   logger = get_logger(__name__)

   def main(verbose: int):
       setup_logging(verbose)  # First thing
       logger.info("Operation started")
   ```

3. **Verbosity Levels**
   - `0` (no -v): WARNING only
   - `1` (-v): INFO
   - `2` (-vv): DEBUG
   - `3+` (-vvv): TRACE (library internals)

### Best Practices

- Always log to stderr (keeps stdout clean)
- Use structured messages: `logger.info("Found %d files", count)`
- Call `setup_logging()` first in every command
- Enable library loggers at TRACE level in `logging_config.py`

## Shell Completion

### Generate Completion Scripts

```bash
concat-glob-tool completion bash   # Bash completion
concat-glob-tool completion zsh    # Zsh completion
concat-glob-tool completion fish   # Fish completion
```

### Install Completion

```bash
# Bash (temporary)
eval "$(concat-glob-tool completion bash)"

# Bash (permanent)
echo 'eval "$(concat-glob-tool completion bash)"' >> ~/.bashrc

# Zsh (permanent)
echo 'eval "$(concat-glob-tool completion zsh)"' >> ~/.zshrc

# Fish (permanent)
concat-glob-tool completion fish > ~/.config/fish/completions/concat-glob-tool.fish
```

## Security

### Tools

1. **bandit** - Python security linter (~2-3s)
2. **pip-audit** - Dependency CVE scanner (~2-3s)
3. **gitleaks** - Secret detection (~1s, requires `brew install gitleaks`)

### Run Security Checks

```bash
make security              # Run all security checks
make security-bandit       # Python code security
make security-pip-audit    # Dependency vulnerabilities
make security-gitleaks     # Secret detection
```

All security checks run automatically in `make check` and `make pipeline`.

## Installation Methods

### Global Installation (Recommended)

```bash
cd concat-glob-tool
mise trust
mise install
uv sync
make pipeline              # Build and install
```

After installation, `concat-glob-tool` is available globally.

### Local Development

```bash
uv sync
uv run concat-glob-tool [args]
```

### As Library Dependency

```bash
pip install concat-glob-tool
# or
uv add concat-glob-tool
```

## Known Issues & Future Fixes

None currently. Document any SDK bugs or workarounds here with:
- Problem description
- GitHub issue links
- Current workaround implementation
- Steps to fix when upstream resolved
