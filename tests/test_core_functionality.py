"""
Tests for core calculation and formatting functionality.
"""

import sys
from pathlib import Path
from datetime import datetime, timezone

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))

from daysfrom_core import (
    calculate_time_units,
    format_title,
    parse_date_string,
    format_date_display
)


class TestCalculations:
    """Tests for time calculation functions."""

    def test_calculate_days(self):
        """Test days calculation."""
        start = datetime(2025, 1, 1, tzinfo=timezone.utc)
        current = datetime(2025, 1, 11, tzinfo=timezone.utc)

        result = calculate_time_units(start, current)

        assert result['days'] == 10

    def test_calculate_weeks(self):
        """Test weeks calculation."""
        start = datetime(2025, 1, 1, tzinfo=timezone.utc)
        current = datetime(2025, 1, 22, tzinfo=timezone.utc)

        result = calculate_time_units(start, current)

        assert result['weeks'] == 3  # 21 days = 3 weeks

    def test_calculate_months(self):
        """Test months calculation (approximate)."""
        start = datetime(2025, 1, 1, tzinfo=timezone.utc)
        current = datetime(2025, 3, 3, tzinfo=timezone.utc)

        result = calculate_time_units(start, current)

        assert result['months'] == 2  # 61 days = 2 months

    def test_calculate_hours(self):
        """Test hours calculation."""
        start = datetime(2025, 1, 1, 0, 0, 0, tzinfo=timezone.utc)
        current = datetime(2025, 1, 1, 12, 0, 0, tzinfo=timezone.utc)

        result = calculate_time_units(start, current)

        assert result['hours'] == 12

    def test_zero_days(self):
        """Test when start date is same as current date."""
        start = datetime(2025, 1, 1, 0, 0, 0, tzinfo=timezone.utc)
        current = datetime(2025, 1, 1, 12, 0, 0, tzinfo=timezone.utc)

        result = calculate_time_units(start, current)

        assert result['days'] == 0

    def test_current_date_defaults_to_now(self):
        """Test that current_date defaults to now."""
        start = datetime(2020, 1, 1, tzinfo=timezone.utc)

        result = calculate_time_units(start)

        # Should be several years
        assert result['days'] > 1000


class TestFormatting:
    """Tests for formatting functions."""

    def test_format_title_days(self):
        """Test formatting title for days."""
        assert format_title(254, 'days') == "254 D"

    def test_format_title_weeks(self):
        """Test formatting title for weeks."""
        assert format_title(36, 'weeks') == "36 W"

    def test_format_title_months(self):
        """Test formatting title for months."""
        assert format_title(8, 'months') == "8 M"

    def test_format_title_hours(self):
        """Test formatting title for hours."""
        assert format_title(6114, 'hours') == "6114 H"

    def test_format_title_zero(self):
        """Test formatting title with zero value."""
        assert format_title(0, 'days') == "0 D"


class TestDateParsing:
    """Tests for date parsing."""

    def test_parse_valid_date(self):
        """Test parsing a valid date."""
        result = parse_date_string("2025-06-15")

        assert result == datetime(2025, 6, 15, tzinfo=timezone.utc)

    def test_parse_date_with_whitespace(self):
        """Test parsing date with whitespace."""
        result = parse_date_string("  2025-06-15  ")

        assert result == datetime(2025, 6, 15, tzinfo=timezone.utc)

    def test_parse_invalid_date_format(self):
        """Test that invalid format raises ValueError."""
        with pytest.raises(ValueError):
            parse_date_string("invalid-date")

    def test_parse_wrong_format(self):
        """Test that wrong format raises ValueError."""
        with pytest.raises(ValueError):
            parse_date_string("06-15-2025")  # Wrong order

    def test_format_date_display(self):
        """Test date display formatting."""
        date = datetime(2025, 4, 18, tzinfo=timezone.utc)

        result = format_date_display(date)

        assert result == "April 18, 2025"

    def test_format_date_display_different_month(self):
        """Test date formatting with different month."""
        date = datetime(2025, 12, 25, tzinfo=timezone.utc)

        result = format_date_display(date)

        assert result == "December 25, 2025"
