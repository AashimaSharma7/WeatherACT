from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import os
from dotenv import load_dotenv
from weather import get_weather_data
from insights import generate_travel_insights
from suggestions import suggest_locations
from models import WeatherRequest, SuggestionRequest

load_dotenv()

app = FastAPI(title="WeatherAct API", description="Backend for WeatherAct: Weather-based travel insights and suggestions")

@app.get("/weather/{city}")
async def get_city_weather(city: str):
    try:
        weather_data = await get_weather_data(city)
        insights = await generate_travel_insights(city, weather_data)
        return {"city": city, "weather": weather_data, "travel_insights": insights}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/suggest")
async def suggest_travel_locations(request: SuggestionRequest):
    try:
        suggestions = await suggest_locations(
            request.preferred_weather,
            request.max_temperature,
            request.min_temperature,
            request.travel_date
        )
        return {"suggestions": suggestions}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))