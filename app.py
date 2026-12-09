import os
import telebot
from flask import Flask, request
import logging

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

API_TOKEN = '9135436501:AAHpM-DNTM0Xms5y7V6Et1ONcSewJpFiJdo'
ADMIN_ID = 438481938

bot = telebot.TeleBot(API_TOKEN)

@app.route('/', methods=['GET'])
def home():
    return "Football Bot is running on Render! ⚽🚀"

@app.route(f'/{API_TOKEN}', methods=['POST'])
def webhook():
    logger.info("=== ПОЛУЧЕН POST-ЗАПРОС ===")
    try:
        update = telebot.types.Update.de_json(request.stream.read().decode('utf-8'))
        logger.info(f"Update получен: {update}")
        bot.process_new_updates([update])
        logger.info("Update обработан")
        return '', 200
    except Exception as e:
        logger.error(f"Ошибка обработки: {e}")
        return '', 500

@app.route('/set-webhook', methods=['GET'])
def set_webhook():
    hostname = os.environ.get('RENDER_EXTERNAL_HOSTNAME', 'localhost')
    url = f"https://{hostname}/{API_TOKEN}"
    bot.remove_webhook()
    bot.set_webhook(url=url)
    return f"✅ Webhook set to: {url}"

@bot.message_handler(commands=['start'])
def send_welcome(message):
    logger.info(f"=== ОБРАБОТКА /start от {message.from_user.id} ===")
    try:
        text = f"Привет! Футбольный бот работает на Render ⚽🚀\nВаш ID: {message.from_user.id}"
        bot.reply_to(message, text)
        logger.info(f"Ответ отправлен пользователю {message.from_user.id}")
    except Exception as e:
        logger.error(f"Ошибка отправки ответа: {e}")

@bot.message_handler(commands=['scan'])
def handle_scan(message):
    logger.info(f"=== ОБРАБОТКА /scan от {message.from_user.id} ===")
    try:
        bot.reply_to(message, "Сканирую матчи... (тест)")
        logger.info("Ответ на /scan отправлен")
    except Exception as e:
        logger.error(f"Ошибка отправки ответа на /scan: {e}")

@bot.message_handler(commands=['myid'])
def handle_myid(message):
    logger.info(f"=== ОБРАБОТКА /myid от {message.from_user.id} ===")
    try:
        bot.reply_to(message, f"Ваш ID: {message.from_user.id}")
        logger.info("Ответ на /myid отправлен")
    except Exception as e:
        logger.error(f"Ошибка отправки ответа на /myid: {e}")

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)
