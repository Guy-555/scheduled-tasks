import requests
import os

api_key = os.environ.get("API_KEY")
auth_token = os.environ.get("auth_token")
chat_id = os.environ.get("CHAT_ID")
location = os.environ.get("LOCATION")

geo_parameters = {
  "q":location,
  "appid":api_key
}

response = requests.get("http://api.openweathermap.org/geo/1.0/direct", params=geo_parameters)
response.raise_for_status()
geo_data = response.json()[0]

parameters ={
  "lat": geo_data["lat"],
  "lon": geo_data["lon"],
  "cnt": 4,
  "appid":api_key
}

response = requests.get("https://api.openweathermap.org/data/2.5/forecast", params=parameters)
response.raise_for_status()
weathers_data = response.json()
weathers = [weather["weather"][0]["id"] for weather in weathers_data["list"]]

url = f"https://api.telegram.org/bot{auth_token}/sendMessage"

for weather in weathers:
    if weather < 700:
        response = requests.post(
            url,
            json={
                "chat_id": chat_id,
                "text": "It's going to rain today. Remember to bring an umbrella☔",
            },
            timeout=10,
        )
        response.raise_for_status()
        break
