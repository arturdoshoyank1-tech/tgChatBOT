import random

import telebot
from telebot import types

TOKEN = '8678478031:AAEKrDo4ug-V9M4J9C1H1EFNQnsWqVFuqx0'
bot = telebot.TeleBot(TOKEN)

ferrari_cars = [
    {"name": "Ferrari F40", "hp": 478},
    {"name": "Ferrari 488 GTB", "hp": 661},
    {"name": "Ferrari SF90 Stradale", "hp": 986}
]

ferrari_facts = [
    "Ferrari was founded by Enzo Ferrari in 1939.",
    "The iconic prancing horse logo is called 'Cavallino Rampante'.",
    "Ferrari’s headquarters is in Maranello, Italy.",
    "The Ferrari F40 was the last car personally approved by Enzo Ferrari.",
    "Ferrari’s Formula 1 team is the oldest and most successful."
]

ferrari_history = (
    "Ferrari was founded in 1939 by Enzo Ferrari.\n"
    "The first Ferrari car, the 125 S, was built in 1947.\n"
    "Ferrari quickly became dominant in motorsport, especially Formula 1.\n"
    "Scuderia Ferrari is the oldest team in F1 history.\n"
    "Over the decades, Ferrari became a symbol of speed, luxury, and Italian excellence."
)

user_game = {}

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
    btn1 = types.KeyboardButton('Schumacher')
    btn2 = types.KeyboardButton('Leclerc')
    btn3 = types.KeyboardButton('Sainz')
    markup.add(btn1, btn2, btn3)

    bot.send_message(
        message.chat.id,
        "🏎️ Welcome to Ferrari Fan Bot!\nWho is your favorite Ferrari driver?",
        reply_markup=markup
    )

@bot.message_handler(func=lambda message: message.text in ['Schumacher', 'Leclerc', 'Sainz', 'Hamilton'])
def handle_driver_choice(message):
    user_name = message.text

    markup = types.ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
    btn1 = types.KeyboardButton('🏎 Ferrari Facts')
    btn2 = types.KeyboardButton('🎮 Play Game')
    btn3 = types.KeyboardButton('🏁 Ferrari History')
    markup.add(btn1, btn2)
    markup.add(btn3)

    bot.send_message(
        message.chat.id,
        f"Great choice, {user_name}! A true Ferrari fan 🏎️🔥",
        reply_markup=markup
    )

@bot.message_handler(func=lambda message: message.text == '🏎 Ferrari Facts')
def send_fact(message):
    fact = random.choice(ferrari_facts)
    bot.send_message(message.chat.id, f"🏎 Ferrari Fact:\n{fact}")

@bot.message_handler(func=lambda message: message.text == '🏁 Ferrari History')
def send_history(message):
    bot.send_message(message.chat.id, f"🏁 Ferrari History:\n{ferrari_history}")

@bot.message_handler(func=lambda message: message.text == '🎮 Play Game')
def start_game(message):
    chat_id = message.chat.id
    car = random.choice(ferrari_cars)

    user_game[chat_id] = {
        "car": car,
        "attempts": 3
    }

    bot.send_message(
        chat_id,
        f"🏎️ Guess the horsepower of {car['name']}!\nYou have 3 attempts(answer:only number)."
    )

@bot.message_handler(func=lambda message: message.text.isdigit())
def check_guess(message):
    chat_id = message.chat.id

    if chat_id not in user_game:
        bot.send_message(chat_id, "Start a game first!")
        return

    game = user_game[chat_id]
    guess = int(message.text)
    real_hp = game["car"]["hp"]

    if guess == real_hp:
        bot.send_message(chat_id, "🔥 Correct! True Ferrari expert!")
        del user_game[chat_id]
    else:
        game["attempts"] -= 1

        if game["attempts"] > 0:
            hint = "🔺 More horsepower!" if guess < real_hp else "🔻 Less horsepower!"
            bot.send_message(
                chat_id,
                f"❌ Wrong! {hint} Attempts left: {game['attempts']}"
            )
        else:
            bot.send_message(
                chat_id,
                f"💀 Game over! The correct answer was {real_hp} HP"
            )
            del user_game[chat_id]

if __name__ == "__main__":
    print("bot is running")
    bot.infinity_polling()