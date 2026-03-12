import telebot


root = telebot.TeleBot('8385286029:AAEPJH6rKmDXURq-J7yz-gE22bVk25XmUnY')


@root.message_handlers(commands=['start'])
def start(message):
    root.send_message(message.chat.id, 'Дарова ніщета, це бот тіпа щоденника: тут ти можеш дивитись розклад дзвінків та уроків')