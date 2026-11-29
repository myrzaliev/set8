from seasons import calculate_minutes, convert_minutes
from datetime import date
import pytest


def test_calculate_minutes():
    assert calculate_minutes(date(2000, 1, 1), date(2001, 1, 1)) == 527040
    assert calculate_minutes(date(2020, 1, 1), date(2020, 1, 2)) == 1440


def test_convert_minutes():
    assert convert_minutes(525600) == "Five hundred twenty-five thousand six hundred minutes"
    assert convert_minutes(1440) == "One thousand four hundred forty minutes"


def test_negative_minutes():
    assert calculate_minutes(date(2025, 1, 2), date(2025, 1, 1)) == -1440