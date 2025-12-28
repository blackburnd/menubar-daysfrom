"""
Core functionality for menubar-daysfrom - separated for easier testing.
"""

from datetime import datetime, timezone


def calculate_time_units(start_date, current_date=None):
    """
    Calculate time elapsed from start_date.

    Args:
        start_date: datetime object with timezone
        current_date: datetime object with timezone (defaults to now)

    Returns:
        dict with days, weeks, months, hours
    """
    if current_date is None:
        current_date = datetime.now(timezone.utc)

    delta = current_date - start_date

    days = delta.days
    weeks = days // 7
    months = days // 30  # Approximate
    hours = delta.total_seconds() / 3600

    return {
        'days': days,
        'weeks': weeks,
        'months': months,
        'hours': int(hours)
    }


def format_title(value, unit):
    """
    Format the menu bar title.

    Args:
        value: numeric value
        unit: one of 'days', 'weeks', 'months', 'hours'

    Returns:
        formatted string like "254 D"
    """
    unit_map = {
        'days': 'D',
        'weeks': 'W',
        'months': 'M',
        'hours': 'H'
    }

    letter = unit_map.get(unit, 'D')
    return f"{value} {letter}"


def parse_date_string(date_str):
    """
    Parse a date string in YYYY-MM-DD format.

    Args:
        date_str: string in format YYYY-MM-DD

    Returns:
        datetime object with UTC timezone

    Raises:
        ValueError: if date format is invalid
    """
    date_str = date_str.strip()
    parsed_date = datetime.strptime(date_str, "%Y-%m-%d")
    return parsed_date.replace(tzinfo=timezone.utc)


def format_date_display(date_obj):
    """
    Format date for display in menu.

    Args:
        date_obj: datetime object

    Returns:
        string like "April 18, 2025"
    """
    return date_obj.strftime("%B %d, %Y")
