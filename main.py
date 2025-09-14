import telebot
import time

bot = telebot.TeleBot('ВСУНЬ СЮДА СВОЙ ТОКЕН')

@bot.message_handler(commands=['start', 'hello'])
def start(message):
    if message.chat.id == 0000000000:
        bot.send_message(message.chat.id, "Вы забанены!")
    else:
        bot.send_message(message.chat.id, "привет!")

@bot.message_handler(commands=['help'])
def help(message):
    bot.send_message(message.chat.id, "вот текст помощи:\nпомоги cебе не быть чмошником.")
    time.sleep(0.5)
    bot.send_message(message.chat.id, "а вот тестовый текст...\nttttt")

@bot.message_handler(commands=['info'])
def info(message):
    INFO = f"""
    ID Чата: {message.chat.id}
    Имя Пользователя: {message.from_user.first_name}
    Фамилия: {message.from_user.first_name}
    Username: @{message.from_user.username}
    текст сообщения: {message.text}
    """
    bot.send_message(message.chat.id, INFO)



print("bot start...")
bot.polling(none_stop=True)
