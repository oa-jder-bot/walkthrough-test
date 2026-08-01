from src.forecast import (
    Forecast,
    celsius_to_fahrenheit,
    comfort_index,
    summarize,
)


def test_celsius_to_fahrenheit() -> None:
    assert celsius_to_fahrenheit(20) == 68


def test_comfort_index_is_neutral_at_fifty_percent_humidity() -> None:
    forecast = Forecast(temperature_c=20, humidity_percent=50)
    assert comfort_index(forecast) == 20


def test_comfort_index_adjusts_for_humidity() -> None:
    forecast = Forecast(temperature_c=20, humidity_percent=70)
    assert comfort_index(forecast) == 21


def test_summarize_includes_perceived_temperature() -> None:
    forecast = Forecast(temperature_c=20, humidity_percent=70)
    assert summarize(forecast) == "68.0°F · 70% humidity · feels like 21.0°C"
