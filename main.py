import telebot

TOKEN = "9183437691:AAGDDfckJz26N_XsO8Kl_iiw2GDCRHDK4W0"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Salom! Bot ishlayapti ✅")

@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.reply_to(message, "Sen yozding: " + message.text)

print("Bot ishga tushdi...")
bot.polling()
