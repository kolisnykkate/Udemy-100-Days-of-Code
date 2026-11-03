import datetime as dt
from random import choice
import smtplib

MY_EMAIL = "test.kolisnyk@gmail.com"
MY_PASSWORD  = "ikvr tzfd buxj ibyd"

today = dt.date.today()
if today.weekday() == 0:
    with open("quotes.txt", "r") as file:
        quotes = file.readlines()
        today_quote = choice(quotes)
        print(today_quote)

    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL, password=MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=MY_EMAIL,
            msg=f"Subject:Monday Motivation\n\n{today_quote}"
        )



