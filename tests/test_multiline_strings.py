"""Tests for multiline string handling (issues #82, #65, #66)."""

from beautysh import BashFormatter

from . import assert_formatting


def test_multiline_string_empty(fixture_dir):
    """Test that empty multiline strings don't cause indent errors."""
    assert_formatting(fixture_dir, "multiline_empty")


def test_multiline_string_trailing_whitespace(fixture_dir):
    """Test that code after multiline strings with trailing whitespace is indented correctly."""
    assert_formatting(fixture_dir, "multiline_trailing_ws")


def test_multiline_string_ending_newline(fixture_dir):
    """Test that code after multiline strings ending with newline is indented correctly."""
    assert_formatting(fixture_dir, "multiline_newline")


def test_multiline_string_content_preserved(fixture_dir):
    """Test that multiline string contents are not indented."""
    assert_formatting(fixture_dir, "multiline_content")


def test_multiline_string_in_array(fixture_dir):
    """Test multiline strings inside array assignments."""
    assert_formatting(fixture_dir, "multiline_array")


def test_then_after_multiline_command_substitution():
    script = 'if ! dirs="$(\n  find .\n)"; then\necho failed\nfi\n'
    result = BashFormatter().beautify_string(script)
    assert result.error is None
    assert result.output == script.replace("echo failed", "    echo failed")
