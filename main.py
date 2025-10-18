from aiogram import Bot, Dispatcher, types,F
from  aiogram.filters import CommandStart, Command
from aiogram.types import Message
import asyncio
import requests


API_TOKEN = '7948601543:AAE1Z2OyQkMLfYSHk5fvpx08rVG_1LJgh4E'
WEATHER_TOKEN = '580bd54a547f14b4b9a008190ff02eea'
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Type /Weather, /Max_Temp, /Min_Temp, /Feels_like, /Pressure, /Speed  to find weather in any City.")

@dp.message(Command("weather"))
async def ask_city(message: Message):
    await message.answer("Type City Name")
    

@dp.message(F.text)
async def get_weather(message: Message):
    cityName = message.text
    WEATHER_URL = f"http://api.openweathermap.org/data/2.5/weather?q={cityName}&appid={WEATHER_TOKEN}&units=metric"

    data = requests.get(WEATHER_URL).json()

    weather = data['weather'][0]['description']
    temp = data['main']['temp']
    temp_max = data['main']['temp_max']
    temp_min = data['main']['temp_min']
    feels_like = data['main']['feels_like']
    pressure = data['main']['pressure']
    speed = data['wind']['speed']

    await message.answer(f"Weather: {weather}\nTemperature: {temp}")
    await message.answer(f"Temp_max: {temp_max}\nTemperature: {temp}")
    await message.answer(f"Temp_min: {temp_min}")
    await message.answer(f"Feels_like: {feels_like}")
    await message.answer(f"Pressure: {pressure}")
    await message.answer(f"Speed: {speed}")





async def main():
    await dp.start_polling(bot)




if __name__ == '__main__':
    asyncio.run(main())
