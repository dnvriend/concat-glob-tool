"""concat-glob-tool: A tool that concats every file matching the glob patterns

Note: This code was generated with assistance from AI coding tools
and has been reviewed and tested by a human.
"""

from concat_glob_tool.core import (
    ConcatError,
    NoMatchesError,
    OutputExistsError,
    concatenate_files,
    expand_glob_patterns,
    format_separator,
    read_paths_from_stdin,
)

__version__ = "0.1.0"

__all__ = [
    "ConcatError",
    "NoMatchesError",
    "OutputExistsError",
    "concatenate_files",
    "expand_glob_patterns",
    "format_separator",
    "read_paths_from_stdin",
]
