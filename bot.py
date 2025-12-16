# -*- coding: utf-8 -*-

import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import random

TOKEN = "7664145440:AAFO8N83ZVmjnLuU5PoaYaJUAfBFNcC8ihM"

bot = telebot.TeleBot(TOKEN)

# ================= GENERATORS =================
DATA = {
    "nakba": {
        "emoji": "🕊️",
        "line1": [
            "A story shaped by memory and loss",
            "History carries voices from the past",
            "A moment that changed countless lives",
            "Memories that time could not erase"
        ],
        "line2": [
            "Identity remained stronger than displacement",
            "Roots stayed alive despite hardship",
            "Belonging was never erased",
            "Hope survived across generations"
        ]
    },
    "beauty": {
        "emoji": "🌿",
        "line1": [
            "Nature reflects deep cultural heritage",
            "Landscapes carry quiet beauty",
            "Every corner holds timeless charm",
            "The land speaks through its beauty"
        ],
        "line2": [
            "Hope grows through generations",
            "Beauty survives every challenge",
            "Life continues with grace",
            "Peace lives within the land"
        ]
    },
    "maps": {
        "emoji": "🗺️",
        "line1": [
            "Old maps reveal historical truth",
            "Cartography preserves forgotten names",
            "History speaks through preserved lines",
            "Maps tell stories beyond borders"
        ],
        "line2": [
            "Geography cannot erase identity",
            "Time cannot remove heritage",
            "Memory remains stronger than borders",
            "History remembers what maps show"
        ]
    },
    "gaza": {
        "emoji": "🔥",
        "line1": [
            "A place defined by resilience",
            "Strength rises through adversity",
            "Human spirit stands firm",
            "Courage lives in every heart"
        ],
        "line2": [
            "Hope survives difficult moments",
            "Dignity remains unbroken",
            "Life continues with courage",
            "Humanity shines through hardship"
        ]
    }
}

def generate_text(category):
    d = DATA[category]
    l1 = random.choice(d["line1"])
    l2 = random.choice(d["line2"])
    return f"{d['emoji']} {l1}\n{l2}\nPalestine remains 🇵🇸"

# ================= BOT =================
@bot.message_handler(commands=['start'])
def start(message):
    keyboard = InlineKeyboardMarkup(row_width=1)
    keyboard.add(
        InlineKeyboardButton("🕊️ NAKBA 🇵🇸", callback_data="nakba"),
        InlineKeyboardButton("🌿 Beautiful Palestine 🇵🇸", callback_data="beauty"),
        InlineKeyboardButton("🗺️ Historical Maps 🇵🇸", callback_data="maps"),
        InlineKeyboardButton("🔥 GAZA 🇵🇸", callback_data="gaza")
    )
    bot.send_message(message.chat.id, "Choose a category 🇵🇸", reply_markup=keyboard)

@bot.callback_query_handler(func=lambda call: True)
def handle(call):
    category = call.data
    text = generate_text(category)
    bot.send_message(call.message.chat.id, text)

print("Bot is running...")
bot.infinity_polling()
