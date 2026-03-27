import telebot
import os
import requests

API_TOKEN = os.environ["API_TOKEN"]

FORECAST_URL = 'https://api.open-meteo.com/v1/forecast'

LATITUDE = 55.75222
LONGITUDE = 37.61556
CITY_NAME = 'Moscow'

bot = telebot.TeleBot(API_TOKEN)

def get_keyboard():
    keyboard = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(
        telebot.types.KeyboardButton(
            text="Показать погоду"
        )
    )
    return keyboard

def get_weather():
    params = {
        "latitude" : LATITUDE,
        "longitude" : LONGITUDE,
        "current_weather" : "true"
    }
    responce = requests.get(FORECAST_URL, params=params)
    data = responce.json()
    return data

@bot.message_handler(commands=['start'])
def start_message(message):
    bot.send_photo(
        message.chat.id,
        photo=open('TGH.jpg', 'rb'),
        caption="Добро пожалоовать\n\n" \
            "Название города = текущая погода",
        reply_markup=get_keyboard()
    )

@bot.message_handler(func=lambda message: "показать погоду" in message.text.lower())
def show_weather(message):
    weather_data = get_weather()
    current_weather = weather_data["current_weather"]

    temperature = current_weather["temperature"]
    
    bot.send_message(
        message.chat.id,
        text=f"Температура в {CITY_NAME}: {temperature}°C"
    )

bot.infinity_polling()