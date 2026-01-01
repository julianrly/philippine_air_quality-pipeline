import json
import pandas as pd
import requests
from air_quality import locations

def returnWeatherData(lat, lon):
    url = f'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid=374e01128047d390e13e465b31c071e8'
    data = requests.get(url).json()
    return data


mnl_weather = returnWeatherData(*locations['Manila'])
btg_weather = returnWeatherData(*locations['Batangas'])
lgn_weather = returnWeatherData(*locations['Laguna'])
cvt_weather = returnWeatherData(*locations['Cavite'])
ceb_weather = returnWeatherData(*locations['Cebu'])

city_weather = [mnl_weather, btg_weather, lgn_weather, cvt_weather, ceb_weather]


with open('city_weather.json', 'w') as file_obj:
    json.dump(city_weather, file_obj, indent=4)



