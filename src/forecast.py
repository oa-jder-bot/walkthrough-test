"""Tiny forecast helpers used by the walkthrough test repository."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Forecast:
    temperature_c: float
    humidity_percent: float


def celsius_to_fahrenheit(temperature_c: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return temperature_c * 9 / 5 + 32


def comfort_index(forecast: Forecast) -> float:
    """Estimate perceived warmth from temperature and relative humidity."""
    humidity_adjustment = (forecast.humidity_percent - 50) * 0.05
    return forecast.temperature_c + humidity_adjustment


def summarize(forecast: Forecast) -> str:
    """Return a compact forecast including perceived comfort."""
    temperature_f = celsius_to_fahrenheit(forecast.temperature_c)
    perceived_c = comfort_index(forecast)
    return (
        f"{temperature_f:.1f}°F · {forecast.humidity_percent:.0f}% humidity"
        f" · feels like {perceived_c:.1f}°C"
    )
