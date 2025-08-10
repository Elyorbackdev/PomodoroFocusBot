import telebot
import threading
import time
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

bot = telebot.TeleBot('8235970873:AAEbNljDBwrNZCLn6Zl-wKOR0eSlwHzIknE')

timers = {}

def run_timer(chat_id, minutes):
    timers[chat_id] = True
    time.sleep(minutes * 60)
    if timers.get(chat_id):
        bot.send_message(chat_id, "⏰ Time’s up! Take a 5-minute break.")
        break_thread = threading.Thread(target=run_break_timer, args=(chat_id,))
        break_thread.start()

def run_break_timer(chat_id):
    time.sleep(5 * 60)
    bot.send_message(chat_id, "✅ Break is over! Ready to focus again?")
    timers.pop(chat_id, None)

@bot.message_handler(commands=['start'])
def start(message):
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(KeyboardButton("10"), KeyboardButton("20"), KeyboardButton("25"), KeyboardButton("50"))
    markup.add(KeyboardButton("Cancel"))
    bot.send_message(message.chat.id, "🎯 Choose focus time in minutes:", reply_markup=markup)

@bot.message_handler(func=lambda msg: msg.text.isdigit() and msg.text in ["10", "20", "25", "50"])
def start_timer(message):
    chat_id = message.chat.id
    minutes = int(message.text)
    if chat_id in timers:
        bot.send_message(chat_id, "⚠️ Timer already running. Press 'Cancel' to stop it.")
        return
    bot.send_message(chat_id, f"🕒 Timer started for {minutes} minutes.")
    thread = threading.Thread(target=run_timer, args=(chat_id, minutes))
    thread.start()

@bot.message_handler(func=lambda msg: msg.text == "Cancel")
def cancel_timer(message):
    chat_id = message.chat.id
    if timers.pop(chat_id, None):
        bot.send_message(chat_id, "❌ Timer canceled.")
    else:
        bot.send_message(chat_id, "⛔ No active timer.")

bot.polling(none_stop=True)
