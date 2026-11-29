import requests
import smtplib
import os

MY_EMAIL = os.environ.get("MY_EMAIL")
MY_PASSWORD = os.environ.get("MY_PASSWORD")
print("MY_EMAIL set:", MY_EMAIL)
print("MY_PASSWORD set:", MY_PASSWORD)

API_KEY = os.environ.get("OWM_API_KEY")
print("API key loaded:", API_KEY)
MY_LAT = -16.9969
MY_LONG = 145.4230
OWM_ENDPOINT = "https://api.openweathermap.org/data/2.5/forecast"

def send_alert():
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL, password=MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=MY_EMAIL,
            msg="Subject:Rain Alert!\n\nDon't forget your raincoat!",
        )

parameters = {
    "lat": MY_LAT,
    "lon": MY_LONG,
    "appid": API_KEY,
    "units": "metric",
    "cnt": 4,
}

response = requests.get(OWM_ENDPOINT, params=parameters)
response.raise_for_status()
print(response.status_code)
weather_data = response.json()
print(weather_data)
for i in range(4):
    if weather_data["list"][i]["weather"][0]["id"] < 700:
        send_alert()
        break
