def format_number(number: int) -> str:
    """
    Format a number with commas as thousands separators.

    Args:
        number (int): The number to format.

    Returns:
        str: The formatted number as a string.
    """
    return f"{number:,}".replace(",", " ")

def clean_string(s: str) -> str:
    """
    Clean a string by stripping leading/trailing whitespace and replacing multiple spaces with a single space.

    Args:
        s (str): The string to clean.
    Returns:
        str: The cleaned string.
    """
    return s.strip().lower().replace(' ', '_').replace(':', '').replace(',', '').replace('\'', '')
