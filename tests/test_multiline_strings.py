"""Tests for multiline string handling (issues #82, #65, #66)."""

import pytest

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


@pytest.mark.parametrize(
    "script",
    [
        'echo "hello\nworld" # ""; then x\necho done\n',
        '# @formatter:off\nif echo "hello\nworld"; then\nfail\nfi\n# @formatter:on\necho done\n',
        'msg="hello\n\\"; then\nend"\necho \'"; fi \'\n',
        'if true; then echo "hello\nworld"; fi\necho done\n',
        'for x in a b; do echo "hello\nworld"; done\necho done\n',
        'if echo "hello\nworld\\\\"; then\n    echo ok\nfi\n',
        "if echo 'hello\nworld\\'; then\n    echo ok\nfi\n",
    ],
)
def test_multiline_shell_context(script):
    result = BashFormatter().beautify_string(script)
    assert result.error is None
    assert result.output == script


@pytest.mark.parametrize(
    "script",
    [
        'echo "a\nb" then\necho ok\n',
        'if true; then\n    echo "a\ncat << EOF\nb"\n    echo ok\nfi\n',
        'if x; then\n    echo hi\nfi; echo "a\nb"\n',
        'if true; then\n    msg="a\n$(printf "x")\nb"\n    : "ok"\nfi\n',
        'if true; then\n    msg="a\nb"; other="c\nd"\n    : "ok"\nfi\n',
        'f() {\n    echo "a\nb"; }\n',
        'echo "a\nb"; f() {\n    echo hi\n}\n',
        'echo "a\nb"; case x in\n    x) echo ok ;;\nesac\n',
        'if true; then\n    msg="$(\n  printf "x"\n)"\n    echo done\nfi\n',
    ],
)
def test_multiline_shell_state(script):
    result = BashFormatter().beautify_string(script)
    assert result.error is None
    assert result.output == script
