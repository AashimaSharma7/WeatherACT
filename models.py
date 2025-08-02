from pydantic import BaseModel
from typing import Optional, List

class WeatherRequest(BaseModel):
    city: str

class SuggestionRequest(BaseModel):
    preferred_weather: str
    country: Optional[str] = None
    state: Optional[str] = None
    max_temperature: Optional[float] = None
    min_temperature: Optional[float] = None
    travel_date: Optional[str] = None



class SuggetsionItem(BaseModel):
    city: str
    country: str
    reason: str
    best_time: str
    insights: str

    
class SuggestionOutput(BaseModel):
    questions: List[SuggetsionItem]