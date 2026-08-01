from src.forecast import Forecast, celsius_to_fahrenheit, summarize


def test_celsius_to_fahrenheit() -> None:
    assert celsius_to_fahrenheit(20) == 68


def test_summarize() -> None:
    forecast = Forecast(temperature_c=20, humidity_percent=55)
    assert summarize(forecast) == "68.0°F · 55% humidity"
