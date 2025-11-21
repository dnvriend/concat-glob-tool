"""Tests for core concatenation logic.

Note: This code was generated with assistance from AI coding tools
and has been reviewed and tested by a human.
"""

from pathlib import Path

import pytest

from concat_glob_tool.core import (
    NoMatchesError,
    OutputExistsError,
    concatenate_files,
    expand_glob_patterns,
    format_separator,
)


def test_format_separator() -> None:
    """Test separator formatting."""
    result = format_separator("test.py", "---")
    assert result == "\n---\n# test.py\n---\n"

    result = format_separator("file.txt", "===")
    assert result == "\n===\n# file.txt\n===\n"


def test_expand_glob_patterns_single_pattern(tmp_path: Path) -> None:
    """Test expanding a single glob pattern."""
    # Create test files
    (tmp_path / "test1.py").write_text("content1")
    (tmp_path / "test2.py").write_text("content2")
    (tmp_path / "test.txt").write_text("content3")

    # Test single pattern
    files = expand_glob_patterns([str(tmp_path / "*.py")])
    assert len(files) == 2
    assert all(f.suffix == ".py" for f in files)


def test_expand_glob_patterns_multiple_patterns(tmp_path: Path) -> None:
    """Test expanding multiple glob patterns."""
    # Create test files
    (tmp_path / "test1.py").write_text("content1")
    (tmp_path / "test2.md").write_text("content2")
    (tmp_path / "test3.txt").write_text("content3")

    # Test multiple patterns
    files = expand_glob_patterns([str(tmp_path / "*.py"), str(tmp_path / "*.md")])
    assert len(files) == 2
    assert {f.suffix for f in files} == {".py", ".md"}


def test_expand_glob_patterns_no_matches(tmp_path: Path) -> None:
    """Test error when no files match."""
    with pytest.raises(NoMatchesError) as exc_info:
        expand_glob_patterns([str(tmp_path / "*.nonexistent")])

    assert "No files matched" in str(exc_info.value)
    assert "Solution:" in str(exc_info.value)


def test_concatenate_files_dry_run(tmp_path: Path) -> None:
    """Test dry-run mode doesn't write files."""
    # Create test files
    file1 = tmp_path / "test1.txt"
    file2 = tmp_path / "test2.txt"
    file1.write_text("content1")
    file2.write_text("content2")

    output = tmp_path / "output.txt"

    # Run in dry-run mode
    result = concatenate_files(
        files=[file1, file2],
        output_file=output,
        separator="---",
        force=False,
        dry_run=True,
    )

    # Verify no file was created
    assert not output.exists()
    assert result["files_count"] == 2
    assert result["bytes_written"] == 0


def test_concatenate_files_basic(tmp_path: Path) -> None:
    """Test basic file concatenation."""
    # Create test files
    file1 = tmp_path / "test1.txt"
    file2 = tmp_path / "test2.txt"
    file1.write_text("content1")
    file2.write_text("content2")

    output = tmp_path / "output.txt"

    # Concatenate
    result = concatenate_files(
        files=[file1, file2],
        output_file=output,
        separator="---",
        force=False,
        dry_run=False,
    )

    # Verify output
    assert output.exists()
    assert result["files_count"] == 2
    assert result["bytes_written"] > 0

    # Check content
    content = output.read_text()
    assert "content1" in content
    assert "content2" in content
    assert "---" in content
    assert f"# {file2}" in content


def test_concatenate_files_output_exists_no_force(tmp_path: Path) -> None:
    """Test error when output exists and force is False."""
    file1 = tmp_path / "test1.txt"
    file1.write_text("content1")

    output = tmp_path / "output.txt"
    output.write_text("existing")

    with pytest.raises(OutputExistsError) as exc_info:
        concatenate_files(
            files=[file1],
            output_file=output,
            separator="---",
            force=False,
            dry_run=False,
        )

    assert "already exists" in str(exc_info.value)
    assert "Solution:" in str(exc_info.value)


def test_concatenate_files_output_exists_with_force(tmp_path: Path) -> None:
    """Test overwriting output file with force=True."""
    file1 = tmp_path / "test1.txt"
    file1.write_text("content1")

    output = tmp_path / "output.txt"
    output.write_text("existing")

    # Should succeed with force
    result = concatenate_files(
        files=[file1],
        output_file=output,
        separator="---",
        force=True,
        dry_run=False,
    )

    assert result["files_count"] == 1
    content = output.read_text()
    assert "content1" in content
    assert "existing" not in content


def test_concatenate_files_custom_separator(tmp_path: Path) -> None:
    """Test custom separator."""
    file1 = tmp_path / "test1.txt"
    file2 = tmp_path / "test2.txt"
    file1.write_text("content1")
    file2.write_text("content2")

    output = tmp_path / "output.txt"

    concatenate_files(
        files=[file1, file2],
        output_file=output,
        separator="===",
        force=False,
        dry_run=False,
    )

    content = output.read_text()
    assert "===" in content
    assert f"# {file2}" in content
