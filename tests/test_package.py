"""Tests for the package's public surface."""

import data_markdown_table_csv as package


def test_all_lists_the_public_api():
    assert sorted(package.__all__) == ["__version__", "greet"]


def test_every_name_in_all_exists():
    for name in package.__all__:
        assert hasattr(package, name)


def test_greet_accepts_an_empty_name():
    assert package.greet("") == "hello, "
