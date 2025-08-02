from litellm import acompletion
import os
from typing import Optional, List
from datetime import datetime
import json
from models import SuggestionRequest, SuggestionOutput
async def suggest_locations(
    preferred_weather: str,
    country: Optional[str] = None,
    state: Optional[str] = None,
    max_temperature: Optional[float] = None,
    min_temperature: Optional[float] = None,
    travel_date: Optional[str] = None
) -> List[dict]:
    prompt = f"""
    You are a travel assistant for WeatherAct. Suggest 3 travel destinations based on:
    - Preferred weather: {preferred_weather}
    - Country: {country}
    - State: {state if state else 'Any'}
    - Max temperature: {max_temperature if max_temperature is not None else 'Any'}°C
    - Min temperature: {min_temperature if min_temperature is not None else 'Any'}°C
    - Travel date: {travel_date if travel_date else 'Any time'}
    
    For each destination, provide:
    - City name
    - Country
    - Why it matches the preferred weather
    - Best time to visit
    - Additional travel insights (e.g., attractions, precautions)

    Rules for suggesting a place:
    - Ensure the place has a climate that matches the preferred weather.
    - Try to suggest places that are not too far from the user's current location.
    - Provide practical insights that would help the user plan their trip effectively.
    - provide the suggestions for the user's same country. context for country : {country }
    - keep the suggestions balanced in terms of distance, culture, and geography. 


    Return the response as a JSON array of 3 objects, like this:
   
        [(
            "city": ( name of the city),
            "country": (name of the country),
            "reason": "<reason>",
            "best_time": (Best time to visit, time),
            "insights": (insights),
          ) 
        ,

        (
            "city": ( name of the city),
            "country": (name of the country),       
            "reason": "<reason>",
            "best_time": (Best time to visit, time),    
            "insights": (insights),
            ),
        ...
        )]
       Format the output as a JSON list of 3 such dictionaries.

    
    Ensure the response is valid JSON and contains exactly 3 suggestions. If unable to provide 3, include placeholders with an explanation.
"""
    
    try:
        # response_dict= {
        #     "city": None,
        #     "country": None,
        #     "reason": None,
        #     "best_time": None,
        #     "insights": None
        # }

        
        response = await acompletion(
            model="gpt-4o", 
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1024,
            api_key=os.getenv("OPENAI_API_KEY"),
            response_format=SuggestionOutput
        )
        suggestions_text = response.choices[0].message.content
        result =json.loads(suggestions_text)
        # response_dict["city"] = result.get("City")
        # response_dict["country"] = result.get("Country")  
        # response_dict["reason"] = result.get("Why it matches")
        # response_dict["best_time"] = result.get("Best time to visit")
        # response_dict["insights"] = result.get("Insights")

        return result
    except Exception as e:
        return [{"error": f"Failed to generate suggestions: {str(e)}"}]