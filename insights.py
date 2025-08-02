from litellm import completion
import litellm
import os
from typing import Dict, Any, List

async def generate_travel_insights(city: str, weather_data: Dict[str, Any]) -> str:
    prompt = f"""
    You are a travel assistant for WeatherAct. Based on the following weather data for {city}, provide travel insights:
    - Current weather: {weather_data['current']['weather'][0]['description']}, {weather_data['current']['main']['temp']}°C
    - Historical (past 2 days): {', '.join([f"{item['date']}: {item['weather']}" for item in weather_data['historical']])}
    - Forecast (next 2 days): {', '.join([f"{item['dt_txt']}: {item['weather'][0]['description']}" for item in weather_data['forecast']])}
    
    Provide insights on whether it's a good time to visit {city}, any precautions (e.g., heavy rain, extreme heat), and general travel advice.
    """
    
    try:
        response = await litellm.acompletion(
            model="gpt-4o",  # Replace with your preferred model
            messages=[{"role": "user", "content": prompt}],
            api_key=os.getenv("OPENAI_API_KEY")
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Failed to generate insights: {str(e)}"