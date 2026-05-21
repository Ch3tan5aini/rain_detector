import os
import requests
from twilio.rest import Client
from dotenv import load_dotenv
load_dotenv()

API_KEY = "cfaefdf1b0bbfb94b86aebb43d7d29a3"
MY_LAT = "22.677356298303337"
MY_LON = "75.87910938192293"
COUNT = "4"
account_sid = os.environ["TWILIO_ACCOUNT_SID"]
auth_token = os.environ["TWILIO_AUTH_TOKEN"]

response = requests.get(f"https://api.openweathermap.org/data/2.5/forecast?lat={MY_LAT}&lon={MY_LON}&cnt={COUNT}&appid={API_KEY}")
response.raise_for_status()

data = response.json()
print(data["cod"])
is_raining = False

for i in data["list"]:
    weather_id = i["weather"][0]["id"]
    if weather_id < 700:
        is_raining = True

if is_raining:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        from_='+19127583496',
        to='+916376897745',
        body='Hello Today Will be Raining, Bring Your Umbrella With You☔'
    )
    print(message.status)