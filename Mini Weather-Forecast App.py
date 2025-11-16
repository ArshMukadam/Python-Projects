import requests
from datetime import datetime

API_KEY = "938b767964f4202fc155ff286bc62b2f"

try:
    print("\n********Weather App*********\n")
    city = input("Enter the city name to check it's weather: ")

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    response.raise_for_status()

    data = response.json()

    temp = data['main']['temp']
    feels_like = data['main']['feels_like']
    humidity = data['main']['humidity']
    condition = data['weather'][0]['description']
 
    print("\n" + "="*45)
    print(f"Weather report for {city.title()}")
    print("="*45)

    print(f"Temperature : {temp}°C")
    print(f"Feels like : {feels_like}°C")
    print(f"Condition : {condition.title()}")
    print(f"Humidity : {humidity}%")
    print("="*45)

except requests.exceptions.HTTPError:
    print(" City not found.")
except requests.exceptions.ConnectionError:
    print(" Check your Internet connection.")
except KeyError as e:
    print(" Unexpected API response format. Missing key:", e)
except Exception as e:
    print(" Something went wrong:", e)
    