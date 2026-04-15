def increment_value(x: int) -> int:
    """
    Increments the given integer value by 1.

    Args:
        x (int): The value to be incremented.

    Returns:
        int: The incremented value.

    Raises:
        TypeError: If the input is not an integer.
    """
    if not isinstance(x, int):
        raise TypeError("Input must be an integer.")
    return x + 1