"""Tests for list utility functions."""

from claude_code.list_utils import add_item


def test_add_item_to_empty_list():
    """Test adding an item to an empty list."""
    result = add_item([], "test")
    assert result == ["test"]


def test_add_item_to_existing_list():
    """Test adding an item to a list with existing items."""
    result = add_item([1, 2], 3)
    assert result == [1, 2, 3]
