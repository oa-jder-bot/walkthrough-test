"""Tiny forecast helpers used by the walkthrough test repository."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Forecast:
    temperature_c: float
    humidity_percent: float


def celsius_to_fahrenheit(temperature_c: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return temperature_c * 9 / 5 + 32


def summarize(forecast: Forecast) -> str:
    """Return a compact, human-readable forecast."""
    temperature_f = celsius_to_fahrenheit(forecast.temperature_c)
    return f"{temperature_f:.1f}°F · {forecast.humidity_percent:.0f}% humidity"
