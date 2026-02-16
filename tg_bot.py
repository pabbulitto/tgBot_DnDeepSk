#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Telegram Bot для D&D Master с DeepSeek
Информативное приветствие, но без лишних кнопок
"""

import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes

# ========== НАСТРОЙКИ ==========
BOT_TOKEN = "8244093350:AAE-t1sIkLvstDW-nK6U1rhxUpV4lXEfjYs"
WEBAPP_URL = "https://pabbulitto.github.io/dnd-deepseek/"  
# ================================

# Включаем логирование
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Отправляет информативное сообщение с кнопкой для открытия WebApp"""
    
    # Создаем Inline-кнопку (внутри сообщения, а не внизу)
    keyboard = [[
        InlineKeyboardButton(
            "🎮 Запустить D&D Мастера", 
            web_app=WebAppInfo(url=WEBAPP_URL)
        )
    ]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    # Информативный текст
    welcome_text = (
        "🎲 **D&D Мастер с DeepSeek**\n\n"
        "Добро пожаловать в мир подземелий и драконов!\n\n"
        "**Что тебя ждет:**\n"
        "• 3 мира: фэнтези, киберпанк, постапокалипсис\n"
        "• 3 атмосферы: эпичная, юморная, хоррор\n"
        "• Создание персонажа, броски кубиков, инвентарь\n"
        "• DeepSeek в роли Мастера Подземелий\n\n"
        "✨ **Всё это работает прямо в Telegram!**\n\n"
        "👇 Нажми кнопку ниже, чтобы начать приключение"
    )
    
    await update.message.reply_text(
        welcome_text,
        parse_mode='Markdown',
        reply_markup=reply_markup  # Это inline-кнопка, не reply
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Короткая справка"""
    help_text = (
        "📖 **Как играть**\n\n"
        "1. Нажми /start\n"
        "2. Нажми кнопку 'Запустить D&D Мастера'\n"
        "3. Выбери мир и атмосферу\n"
        "4. Введи имя персонажа\n"
        "5. Играй!\n\n"
        "Все команды доступны внутри игры."
    )
    await update.message.reply_text(help_text, parse_mode='Markdown')

def main():
    """Запуск бота"""
    
    # Создаем приложение
    app = Application.builder().token(BOT_TOKEN).build()

    # Добавляем обработчики
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))  # оставил для справки

    # Запускаем бота
    print("🤖 Бот запущен! Напиши /start в Telegram")
    app.run_polling()

if __name__ == "__main__":
    main()
