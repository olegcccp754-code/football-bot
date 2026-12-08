import os
import telebot
from flask import Flask, request

app = Flask(__name__)

API_TOKEN = '9135436501:AAHpM-DNTM0Xms5y7V6Et1ONcSewJpFiJdo'
ADMIN_ID = 438481938

bot = telebot.TeleBot(API_TOKEN)

@app.route('/', methods=['GET'])
def home():
    return "Football Bot is running on Render! ⚽🚀"

@app.route(f'/{API_TOKEN}', methods=['POST'])
def webhook():
    update = telebot.types.Update.de_json(request.stream.read().decode('utf-8'))
    bot.process_new_updates([update])
    return '', 200

@app.route('/set-webhook', methods=['GET'])
def set_webhook():
    hostname = os.environ.get('RENDER_EXTERNAL_HOSTNAME', 'localhost')
    url = f"https://{hostname}/{API_TOKEN}"
    bot.remove_webhook()
    bot.set_webhook(url=url)
    return f"✅ Webhook set to: {url}"

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, f"Привет! Футбольный бот работает на Render ⚽🚀\nВаш ID: {message.from_user.id}")

@bot.message_handler(commands=['scan'])
def handle_scan(message):
    bot.reply_to(message, "Сканирую матчи... (тест)")

@bot.message_handler(commands=['myid'])
def handle_myid(message):
    bot.reply_to(message, f"Ваш ID: {message.from_user.id}")

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)
