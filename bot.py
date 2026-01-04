import telebot

TOKEN = "توکن_تو_اینجا"  # اینجا توکن خودت رو بذار
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "سلام! ربات تستی شما روشن شد 🤖")

@bot.message_handler(func=lambda m: True)
def echo_all(message):
    bot.reply_to(message, f"پیام شما: {message.text}")

bot.polling(none_stop=True)
