"""Tests for the command-line entry point."""

import runpy
import sys

import pytest

from data_markdown_table_csv import __version__, cli


def test_parser_defaults_to_world():
    """With no arguments the CLI greets the world."""
    assert cli.build_parser().parse_args([]).name == "world"


def test_parser_takes_a_positional_name():
    assert cli.build_parser().parse_args(["Tester"]).name == "Tester"


def test_parser_prog_is_the_package_name():
    assert cli.build_parser().prog == "data_markdown_table_csv"


def test_main_greets_world_by_default(capsys):
    assert cli.main([]) == 0
    assert capsys.readouterr().out == "hello, world\n"


def test_main_greets_the_given_name(capsys):
    assert cli.main(["Tester"]) == 0
    assert capsys.readouterr().out == "hello, Tester\n"


def test_version_flag_prints_version_and_exits_zero(capsys):
    with pytest.raises(SystemExit) as excinfo:
        cli.main(["--version"])
    assert excinfo.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_unknown_option_exits_two_with_usage(capsys):
    with pytest.raises(SystemExit) as excinfo:
        cli.main(["--not-an-option"])
    assert excinfo.value.code == 2
    captured = capsys.readouterr()
    assert "usage:" in captured.err
    assert captured.out == ""


def test_extra_positional_arguments_are_rejected(capsys):
    with pytest.raises(SystemExit) as excinfo:
        cli.main(["one", "two"])
    assert excinfo.value.code == 2
    assert "unrecognized arguments" in capsys.readouterr().err


def test_running_as_a_module_executes_main(monkeypatch, capsys):
    """The ``if __name__ == "__main__"`` guard runs main() and exits 0."""
    monkeypatch.setattr(sys, "argv", ["data_markdown_table_csv"])
    with pytest.raises(SystemExit) as excinfo:
        runpy.run_path(cli.__file__, run_name="__main__")
    assert excinfo.value.code == 0
    assert capsys.readouterr().out == "hello, world\n"
