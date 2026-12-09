import os
import telebot
from flask import Flask, request
import logging

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# ===== БЕЗОПАСНОСТЬ: токены из переменных окружения =====
API_TOKEN = os.getenv('BOT_TOKEN')  # ← ЭТА СТРОКА БЫЛА ПОТЕРЯНА!
ADMIN_ID = int(os.getenv('ADMIN_ID', '0'))

if not API_TOKEN:
    raise ValueError("BOT_TOKEN не установлен в переменных окружения!")

bot = telebot.TeleBot(API_TOKEN)

# ===== ОБРАБОТЧИКИ КОМАНД =====

@bot.message_handler(commands=['start'])
def handle_start(message):
    """Команда /start"""
    bot.reply_to(message, 
        "👋 Привет! Я спортивный аналитик.\n\n"
        "Доступные команды:\n"
        "/scan — найти валуйные ставки\n"
        "/stats — статистика бота\n"
        "/help — помощь"
    )
    logger.info(f"Пользователь {message.from_user.id} написал /start")

@bot.message_handler(commands=['help'])
def handle_help(message):
    """Команда /help"""
    bot.reply_to(message,
        "🤖 Спортивный аналитик-бот\n\n"
        "Я анализирую матчи и ищу валуйные ставки.\n"
        "Использую ML-модель + данные API-Football.\n\n"
        "Команды:\n"
        "/scan — сканировать матчи\n"
        "/stats — статистика\n"
        "/start — начать заново"
    )

@bot.message_handler(commands=['scan'])
def handle_scan(message):
    """Команда /scan — главная функция"""
    bot.reply_to(message, "🔍 Сканирую матчи... Подождите 30 секунд.")
    
    try:
        response = (
            "🟢 #1: Пример матча\n"
            "   Лига: Пример\n"
            "   🏆 Прогноз: П1\n"
            "   🎯 Кэф: 1.85 | EV: 5.0%\n"
            "   📊 Score: 75/100\n"
        )
        bot.reply_to(message, response)
    except Exception as e:
        logger.error(f"Ошибка при сканировании: {e}")
        bot.reply_to(message, f"❌ Ошибка: {str(e)}")

@bot.message_handler(commands=['stats'])
def handle_stats(message):
    """Команда /stats"""
    bot.reply_to(message, "📊 Статистика бота:\n\nЗапущен и работает ✅")

@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    """Обработка всех остальных сообщений"""
    bot.reply_to(message, 
        "Я понимаю только команды. Напишите /help для списка команд."
    )

# ===== WEBHOOK НАСТРОЙКА =====

@app.route('/' + API_TOKEN, methods=['POST'])
def webhook():
    """Обработка входящих обновлений от Telegram"""
    if request.headers.get('content-type') == 'application/json':
        json_string = request.get_data().decode('utf-8')
        update = telebot.types.Update.de_json(json_string)
        bot.process_new_updates([update])
        return '', 200
    else:
        return 'Unsupported Media Type', 415

@app.route('/')
def index():
    """Главная страница — проверка, что бот жив"""
    return "🤖 Football Analytics Bot is running!"

@app.route('/health')
def health():
    """Health check для Render/UptimeRobot"""
    return "OK", 200

# ===== ЗАПУСК =====

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    logger.info(f"Запуск сервера на порту {port}")
    app.run(host='0.0.0.0', port=port)
