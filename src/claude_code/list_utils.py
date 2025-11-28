"""Simple list utility functions."""


def add_item(items: list, item) -> list:
    """
    Add an item to a list and return it.

    Args:
        items: The list to add to
        item: The item to add

    Returns:
        The modified list
    """
    items.append(item)
    return items
