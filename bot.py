import telebot
import requests

# 🔐 Tokenlar
BOT_TOKEN = "8432032158:AAEOQg_WTfJ1EHikF9A3GnBu-qtURKGIOF0"
WEATHER_API_KEY = "68e7f2b951578d611202fb081e0a5407"

# 🤖 Botni yaratish
bot = telebot.TeleBot(BOT_TOKEN)

# 🟢 /start komandasi
@bot.message_handler(commands=['start'])
def start_message(message):
    welcome_text = (
        "🌤 Ob-havo botiga xush kelibsiz!\n"
        "Shahar nomini kiriting: masalan, *Samarqand* yoki *Toshkent*.\n"
        "Men sizga hozirgi harorat va ob-havo holatini aytaman."
    )
    bot.send_message(message.chat.id, welcome_text, parse_mode="Markdown")

# 🌍 Shahar nomiga ob-havo javobi
@bot.message_handler(func=lambda message: True)
def send_weather(message):
    city = message.text.strip()
    url = (
        f"http://api.openweathermap.org/data/2.5/weather?"
        f"q={city}&appid={WEATHER_API_KEY}&units=metric&lang=uz"
    )

    try:
        response = requests.get(url).json()

        if response.get("cod") != 200:
            bot.send_message(message.chat.id, "❌ Shahar topilmadi. Iltimos, to‘g‘ri nom kiriting.")
            return

        temp = response["main"]["temp"]
        desc = response["weather"][0]["description"].capitalize()
        country = response["sys"]["country"]

        reply = (
            f"📍 {city.title()}, {country}\n"
            f"🌡 Harorat: {temp}°C\n"
            f"🌥 Holat: {desc}"
        )
        bot.send_message(message.chat.id, reply)

    except Exception as e:
        bot.send_message(message.chat.id, "⚠ Xatolik yuz berdi. Keyinroq urinib ko‘ring.")

# 🔁 Botni ishga tushirish
bot.polling()