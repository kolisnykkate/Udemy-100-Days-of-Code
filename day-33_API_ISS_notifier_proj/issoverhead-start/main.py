import requests
from datetime import datetime
import smtplib
import os

MY_LAT = 21.027763
MY_LONG = 105.834160

MY_EMAIL = os.environ.get("MY_EMAIL")
MY_PASSWORD = os.environ.get("MY_PASSWORD")

def is_nearby(iss_latitude, iss_longitude):
    return (iss_latitude - 5 <= MY_LAT <= iss_latitude + 5
         and iss_longitude - 5 <= MY_LONG <= iss_longitude + 5)

def is_dark(time_now, sunrise, sunset):
    return (sunrise >= time_now.hour or time_now.hour >= sunset)

response = requests.get(url="http://api.open-notify.org/iss-now.json")

response.raise_for_status()
data = response.json()
iss_latitude = float(data["iss_position"]["latitude"])

#Your position is within +5 or -5 degrees of the ISS position.

iss_longitude = float(data["iss_position"]["longitude"])

parameters = {
    "lat": MY_LAT,
    "lng": MY_LONG,
    "formatted": 0,
    "tzid": "Asia/Ho_Chi_Minh",
}
response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()
data = response.json()
sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

time_now = datetime.now()

if is_nearby(iss_latitude, iss_longitude) and is_dark(time_now, sunrise, sunset):
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL, password=MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs="kolisnyk.kolisnyk@gmail.com",
            msg="Subject:Look Up!\n\nThe ISS is nearby!")
#If the ISS is close to my current position
# and it is currently dark
# Then send me an email to tell me to look up.
# BONUS: run the code every 60 seconds.



