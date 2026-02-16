from telebot import TeleBot
from config import bot_token
from telebot import types


TOKEN = bot_token
bot = TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start_handler(message: types.Message):
    bot.send_message(message.chat.id, f"Assalome alaykum{message.from_user.full_name}")



print("bot ishga tushdi")
bot.infinity_polling