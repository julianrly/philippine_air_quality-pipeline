import requests
import pandas as pd
import json




def returnCityData(lat, lon):
    url = f"http://api.airvisual.com/v2/nearest_city?lat={lat}&lon={lon}&key=f6dd2d60-640d-4516-a5e7-eb62ad899be4"
    data = requests.get(url).json()
    
    return data


locations = {
    "Manila"      : (14.6206, 120.9660),#
    "Batangas" :   (13.7565, 121.0583),#
    "Laguna" : (14.1751, 121.2434),#
    "Cavite" : (14.4791, 120.8966),#
    "Cebu" : (10.3157, 123.8854),#
}


mnl_data = returnCityData(*locations['Manila'])
btg_data = returnCityData(*locations['Batangas'])
lgn_data = returnCityData(*locations['Laguna'])
cvt_data = returnCityData(*locations['Cavite'])
ceb_data = returnCityData(*locations['Cebu'])


cities = [
    mnl_data,
    btg_data,
    lgn_data,
    cvt_data,
    ceb_data
]


with open('air_quality.json', 'w') as file_obj:
    json.dump(cities, file_obj, indent=4)


