import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEATHERAPI_KEY")
city = input("Enter city name: ")

if not city:
    print("Enter a valid city name")
elif not city.replace(" ", "").isalpha():
    print("Please enter letters only.")
else:
    url = f"https://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}&aqi=no"
    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        print("\nWeather Details")
        print("-------------------")
        print("City       :", data['location']['name'], ",", data['location']['country'])
        print("Temperature:", data['current']['temp_c'], "°C")
        print("Humidity   :", data['current']['humidity'], "%")
        print("Condition  :", data['current']['condition']['text'])
        print("Wind Speed :", data['current']['wind_kph'], "km/h")
        print("Feels Like :", data['current']['feelslike_c'], "°C")
    else:
        print("Error:", data['error']['message'])