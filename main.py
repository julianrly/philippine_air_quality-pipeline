import pandas as pd
import json


with open('city_weather.json', 'r') as file_obj:
    weather_data = json.load(file_obj)

with open('air_quality.json', 'r') as file_obj:
    aq_data = json.load(file_obj)


all_data = list() #storage

for i in range(5):
    main = weather_data[i]['main']
    weather = weather_data[i]['weather'][0]
    

    pollution = aq_data[i]['data']['current']['pollution']
    aq_weather = aq_data[i]['data']['current']['weather']

    city_name = weather_data[i]['name']  # city from first json
    aq_city = aq_data[i]['data']['city'] # city from AQ json (optional check)

    combined = {
        "city": city_name,
        **main,
        **weather,
        **pollution,
        **aq_weather
    }
    
    all_data.append(combined)


df = pd.DataFrame(all_data)

print(df['ts'])