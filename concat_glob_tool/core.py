"""Core file concatenation logic.

Note: This code was generated with assistance from AI coding tools
and has been reviewed and tested by a human.
"""

import glob
import os
import sys
from pathlib import Path


class ConcatError(Exception):
    """Base exception for concatenation errors."""

    pass


class NoMatchesError(ConcatError):
    """Raised when no files match the given patterns."""

    pass


class OutputExistsError(ConcatError):
    """Raised when output file exists and force is False."""

    pass


def expand_glob_patterns(patterns: list[str]) -> list[Path]:
    """Expand glob patterns to list of file paths.

    Args:
        patterns: List of glob patterns to expand

    Returns:
        Sorted list of unique file paths that match the patterns

    Raises:
        NoMatchesError: If no files match any of the patterns
    """
    all_files: set[Path] = set()

    for pattern in patterns:
        # Expand user home directory and environment variables
        expanded_pattern = os.path.expanduser(os.path.expandvars(pattern))

        # Find all matching files
        matches = glob.glob(expanded_pattern, recursive=True)

        # Filter to only files (not directories)
        files = [Path(m) for m in matches if os.path.isfile(m)]
        all_files.update(files)

    if not all_files:
        raise NoMatchesError(
            f"No files matched the patterns: {', '.join(patterns)}\n\n"
            "Solution: Verify glob patterns are correct. Examples:\n"
            "  - '*.py' for Python files in current directory\n"
            "  - '**/*.py' for Python files recursively\n"
            "  - 'src/**/*.{py,md}' for Python and Markdown files in src/"
        )

    return sorted(all_files)


def read_paths_from_stdin() -> list[Path]:
    """Read file paths from stdin (one per line).

    Returns:
        List of file paths read from stdin

    Raises:
        NoMatchesError: If no valid file paths provided
        ConcatError: If a provided path is not a file
    """
    paths: list[Path] = []

    for line in sys.stdin:
        path_str = line.strip()
        if not path_str:
            continue

        path = Path(path_str)
        if not path.exists():
            raise ConcatError(
                f"Path does not exist: {path}\n\nSolution: Ensure all paths piped to --stdin exist."
            )
        if not path.is_file():
            raise ConcatError(
                f"Path is not a file: {path}\n\nSolution: Only provide file paths, not directories."
            )

        paths.append(path)

    if not paths:
        raise NoMatchesError(
            "No file paths provided via stdin.\n\n"
            "Solution: Pipe file paths to concat-glob-tool. Example:\n"
            "  find . -name '*.py' | concat-glob-tool --stdin -o output.txt"
        )

    return paths


def format_separator(filename: str, separator_text: str) -> str:
    """Format the separator with filename.

    Args:
        filename: Name of the file
        separator_text: Base separator text (e.g., '---')

    Returns:
        Formatted separator: \\n---\\n# FILENAME\\n---\\n
    """
    return f"\n{separator_text}\n# {filename}\n{separator_text}\n"


def concatenate_files(
    files: list[Path],
    output_file: Path,
    separator: str = "---",
    force: bool = False,
    dry_run: bool = True,
) -> dict[str, int | str]:
    """Concatenate files to output file with separator.

    Args:
        files: List of file paths to concatenate
        output_file: Output file path
        separator: Separator text (default: '---')
        force: Overwrite existing output file
        dry_run: Preview without writing

    Returns:
        Dictionary with operation statistics:
            - files_count: Number of files processed
            - output_file: Output file path as string
            - bytes_written: Total bytes written (0 in dry-run mode)

    Raises:
        OutputExistsError: If output file exists and force is False
    """
    # Check if output file exists
    if output_file.exists() and not force and not dry_run:
        raise OutputExistsError(
            f"Output file already exists: {output_file}\n\n"
            "Solution: Use --force to overwrite or choose a different output file."
        )

    if dry_run:
        return {
            "files_count": len(files),
            "output_file": str(output_file),
            "bytes_written": 0,
        }

    # Open output file in write mode (truncate if exists with force)
    total_bytes = 0
    with output_file.open("w", encoding="utf-8") as outf:
        for idx, file_path in enumerate(files):
            # Add separator before each file except the first
            if idx > 0:
                sep = format_separator(str(file_path), separator)
                total_bytes += outf.write(sep)

            # Write file contents
            with file_path.open("r", encoding="utf-8") as inf:
                content = inf.read()
                total_bytes += outf.write(content)

    return {
        "files_count": len(files),
        "output_file": str(output_file),
        "bytes_written": total_bytes,
    }
