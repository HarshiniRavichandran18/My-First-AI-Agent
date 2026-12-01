from smolagents import tool
from datetime import datetime

@tool
def get_current_time() -> str:
    """
    Get the current local date and time.

    Returns:
        The current date and time.
    """
    return datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
