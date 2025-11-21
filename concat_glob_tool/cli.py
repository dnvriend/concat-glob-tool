"""CLI entry point for concat-glob-tool.

Note: This code was generated with assistance from AI coding tools
and has been reviewed and tested by a human.
"""

import sys
from pathlib import Path

import click

from concat_glob_tool.core import (
    ConcatError,
    NoMatchesError,
    OutputExistsError,
    concatenate_files,
    expand_glob_patterns,
    read_paths_from_stdin,
)
from concat_glob_tool.logging_config import get_logger, setup_logging

logger = get_logger(__name__)


@click.command()
@click.argument("patterns", nargs=-1, type=str)
@click.option(
    "-o",
    "--output-file",
    required=True,
    type=click.Path(path_type=Path),
    help="Output file path (required)",
)
@click.option(
    "-s",
    "--stdin",
    is_flag=True,
    help="Read file paths from stdin instead of glob patterns",
)
@click.option(
    "--separator",
    default="---",
    show_default=True,
    help="Separator text between files",
)
@click.option(
    "-n",
    "--dry-run",
    is_flag=True,
    default=True,
    help="Preview without writing (enabled by default)",
)
@click.option(
    "--no-dry-run",
    "dry_run",
    is_flag=True,
    flag_value=False,
    help="Actually execute the concatenation",
)
@click.option(
    "-f",
    "--force",
    is_flag=True,
    help="Overwrite existing output file",
)
@click.option(
    "-v",
    "--verbose",
    count=True,
    help="Enable verbose output (use -v for INFO, -vv for DEBUG, -vvv for TRACE)",
)
@click.version_option(version="0.1.0")
def main(
    patterns: tuple[str, ...],
    output_file: Path,
    stdin: bool,
    separator: str,
    dry_run: bool,
    force: bool,
    verbose: int,
) -> None:
    """Concatenate files matching glob patterns to output file.

    Concatenates multiple files into a single output file with separators.
    Supports both glob patterns and stdin input.

    \b
    Examples:

    \b
        # Basic usage - concatenate Python files
        concat-glob-tool '*.py' --output-file result.txt --no-dry-run

    \b
        # Multiple patterns with custom separator
        concat-glob-tool '*.py' '*.md' \\
            --output-file combined.txt \\
            --separator '===' \\
            --no-dry-run

    \b
        # Recursive glob pattern
        concat-glob-tool 'src/**/*.py' \\
            --output-file all-code.txt \\
            --no-dry-run

    \b
        # Read paths from stdin
        find . -name '*.py' | concat-glob-tool \\
            --stdin \\
            --output-file output.txt \\
            --no-dry-run

    \b
        # Preview mode (dry-run, default)
        concat-glob-tool '*.py' --output-file result.txt

    \b
        # Force overwrite existing file
        concat-glob-tool '*.py' \\
            --output-file existing.txt \\
            --force \\
            --no-dry-run

    \b
    Output Format:
        Files are concatenated with this separator format:
        ---
        # /path/to/file.py
        ---
        [file contents]
    """
    # Setup logging based on verbosity count
    setup_logging(verbose)

    logger.info("concat-glob-tool started")
    logger.debug("Arguments: patterns=%s, output_file=%s, stdin=%s", patterns, output_file, stdin)

    try:
        # Validate arguments
        if stdin and patterns:
            click.echo(
                "Error: Cannot use both --stdin and glob patterns.\n\n"
                "Solution: Use either --stdin OR provide glob patterns, not both.\n"
                "Examples:\n"
                "  concat-glob-tool '*.py' -o out.txt --no-dry-run\n"
                "  find . -name '*.py' | concat-glob-tool --stdin -o out.txt --no-dry-run",
                err=True,
            )
            sys.exit(1)

        if not stdin and not patterns:
            click.echo(
                "Error: No input specified.\n\n"
                "Solution: Provide glob patterns OR use --stdin.\n"
                "Examples:\n"
                "  concat-glob-tool '*.py' -o out.txt --no-dry-run\n"
                "  find . -name '*.py' | concat-glob-tool --stdin -o out.txt --no-dry-run",
                err=True,
            )
            sys.exit(1)

        # Get file list
        if stdin:
            logger.info("Reading file paths from stdin")
            files = read_paths_from_stdin()
        else:
            logger.info("Expanding glob patterns: %s", patterns)
            files = expand_glob_patterns(list(patterns))

        logger.info("Found %d files to concatenate", len(files))
        logger.debug("Files: %s", [str(f) for f in files])

        # Show preview in dry-run mode
        if dry_run:
            click.echo(f"[DRY-RUN] Would concatenate {len(files)} files to: {output_file}")
            click.echo("\nFiles to concatenate:")
            for f in files:
                click.echo(f"  - {f}")
            click.echo(f"\nSeparator format: \\n{separator}\\n# FILENAME\\n{separator}\\n")
            click.echo("\nTo execute, add --no-dry-run flag.")
            sys.exit(0)

        # Perform concatenation
        result = concatenate_files(
            files=files,
            output_file=output_file,
            separator=separator,
            force=force,
            dry_run=dry_run,
        )

        # Report success
        click.echo(
            f"Successfully concatenated {result['files_count']} files "
            f"to {result['output_file']} ({result['bytes_written']} bytes)"
        )
        logger.info("Concatenation completed successfully")

    except NoMatchesError as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)
    except OutputExistsError as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)
    except ConcatError as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)
    except Exception as e:
        logger.exception("Unexpected error occurred")
        click.echo(f"Unexpected error: {e}", err=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
