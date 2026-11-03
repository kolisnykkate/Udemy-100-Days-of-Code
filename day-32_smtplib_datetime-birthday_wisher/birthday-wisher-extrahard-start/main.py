##################### Extra Hard Starting Project ######################

# 1. Update the birthdays.csv

# 2. Check if today matches a birthday in the birthdays.csv

# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv

# 4. Send the letter generated in step 3 to that person's email address.

import pandas as pd
import datetime as dt
from random import randint
import smtplib

MY_EMAIL = "test.kolisnyk@gmail.com"
MY_PASSWORD = "ikvr tzfd buxj ibyd"

today = dt.date.today()

data = pd.read_csv("birthdays.csv")
birthdays_today = data.loc[
    (data["month"] == today.month) &
    (data["day"] == today.day)]
bd_name = birthdays_today["name"].to_string(index=False)
bd_email = birthdays_today["email"].to_string(index=False)


rnd_num = randint(1, 3)

if not birthdays_today.empty:
    with open(f"letter_templates/letter_{rnd_num}.txt", "r") as file:
        message = file.read()
        message = message.replace("[NAME]", bd_name)
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL, password=MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=bd_email,
            msg=f"Subject:Happy Birthday!\n\n{message}"
        )

##################### Angela's solution ######################
# It might have worked in the past but not anymore

# today = dt.datetime.now()
# today_tuple = (today.month, today.day)
#
# data = pd.read_csv("birthdays.csv")
# birthdays_dict = {(data["month"], data["day"]): data_row for (index, data_row) in data.iterrows()}
# if today_tuple in birthdays_dict:
#     birthday_person = birthdays_dict[today_tuple]
#     file_path = f"letter_templates/letter_{randint(1,3)}.txt"
#     with open(file_path, "r") as letter_file:
#         contents = letter_file.read()
#         contents = contents.replace("[NAME]", birthday_person["name"])
#
#     with smtplib.SMTP("smtp.gmail.com", 587) as connection:
#         connection.starttls()
#         connection.login(user=MY_EMAIL, password=MY_PASSWORD)
#         connection.sendmail(
#             from_addr=MY_EMAIL,
#             to_addrs=birthday_person["email"],
#             msg=f"Subject:Happy Birthday!\n\n{contents}"
#         )


