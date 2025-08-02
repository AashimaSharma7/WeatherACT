import httpx
import os
from datetime import datetime, timedelta
from typing import Dict, Any

async def get_weather_data(city: str) -> Dict[str, Any]:
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        raise ValueError("OpenWeatherMap API key not found")

    base_url = "http://api.openweathermap.org/data/2.5"
    
    # Current weather
    current_url = f"{base_url}/weather?q={city}&appid={api_key}&units=metric"
    async with httpx.AsyncClient() as client:
        current_response = await client.get(current_url)
        if current_response.status_code != 200:
            raise ValueError(f"Failed to fetch current weather for {city}")
        current_data = current_response.json()

    # Historical weather (past 2 days) - Note: OpenWeatherMap historical data requires paid API
    # For demo, we'll simulate with current data or use a free tier if available
    historical_data = []
    for i in range(1, 3):
        date = (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d")
        historical_data.append({"date": date, "weather": "Simulated historical data"})

    # Forecast (next 2 days)
    forecast_url = f"{base_url}/forecast?q={city}&appid={api_key}&units=metric"
    async with httpx.AsyncClient() as client:
        forecast_response = await client.get(forecast_url)
        if forecast_response.status_code != 200:
            raise ValueError(f"Failed to fetch forecast for {city}")
        forecast_data = forecast_response.json()
        forecast_filtered = [
            item for item in forecast_data["list"]
            if datetime.fromtimestamp(item["dt"]) <= datetime.now() + timedelta(days=2)
        ]

    return {
        "current": current_data,
        "historical": historical_data,
        "forecast": forecast_filtered
    }