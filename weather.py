
import os
import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# ---------------- CONFIG ----------------

WEATHER_API_KEY = "api key"      # ← your API key
CITY = "London"                               # ← city name
UNITS = "standard"                              # metric / imperial / standard

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_USER = "yourpersonal@gmail.com"           # ← your email
EMAIL_PASSWORD = "your_gmail_app_password"          # ← SMTP/app password
EMAIL_TO = "recipientpersonal@gmail.com"            # ← recipient email
EMAIL_SUBJECT = "Weather Condition Notification"

# ---------------- CODE ----------------

def get_weather():
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": CITY,
        "appid": WEATHER_API_KEY,
        "units": UNITS,
    }
    resp = requests.get(url, params=params, timeout=10)
    resp.raise_for_status()
    return resp.json()

def build_message(data):
    city = data.get("name", "Unknown")
    temp = data["main"]["temp"]
    feels = data["main"]["feels_like"]
    desc = data["weather"][0]["description"]
    humidity = data["main"]["humidity"]
    wind = data["wind"]["speed"]

    body = (
        f"Weather in {city}:\n"
        f"- Temperature: {temp}°C\n"
        f"- Feels like: {feels}°C\n"
        f"- Condition: {desc}\n"
        f"- Humidity: {humidity}%\n"
        f"- Wind speed: {wind} m/s\n"
    )
    return body

def send_email(body):
    msg = MIMEMultipart()
    msg["From"] = EMAIL_USER
    msg["To"] = EMAIL_TO
    msg["Subject"] = EMAIL_SUBJECT
    msg.attach(MIMEText(body, "plain"))

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT, timeout=10) as server:
        server.starttls()
        server.login(EMAIL_USER, EMAIL_PASSWORD)
        server.send_message(msg)

def main():
    data = get_weather()
    body = build_message(data)
    send_email(body)
    print("Weather condition notification sent to mail.")

if __name__ == "__main__":
    main()