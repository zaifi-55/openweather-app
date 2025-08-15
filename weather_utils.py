import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OWM_API_KEY")

def get_forecast_by_city(city_name, units="metric"):
    """
    Uses OpenWeatherMap 5-day/3-hour forecast endpoint.
    Returns the JSON response (dict).
    """
    base = "https://api.openweathermap.org/data/2.5/forecast"
    params = {
        "q": city_name,
        "units": units,
        "appid": API_KEY
    }
    
    resp = requests.get(base, params=params, timeout=10)
    resp.raise_for_status()
    return resp.json()

def get_coords_by_city(city_name, limit=1):
    """
    Uses OpenWeatherMap Geocoding API to resolve city -> latitude/longitude.
    Returns a tuple (lat, lon) or None if not found.
    """
    # Fixed: Use the correct geocoding endpoint
    base = "http://api.openweathermap.org/geo/1.0/direct"
    params = {
        "q": city_name,
        "limit": limit,
        "appid": API_KEY
    }
    
    resp = requests.get(base, params=params, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    
    if not data:
        return None
    
    return data[0]["lat"], data[0]["lon"]