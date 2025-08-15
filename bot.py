from telegram import ReplyKeyboardMarkup, Update
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext, ConversationHandler

# === НАСТРОЙКИ ===
TOKEN = "8451851948:AAHZzkRRyVZgtpN4iQLnLyBDbG-cWzkddHc"
ADMIN_ID = 6102106683

# === СТАДИИ ДЛЯ ЗАПИСИ ===
NAME, PHONE, PET, REASON, DATE = range(5)

# Главное меню
main_menu = ReplyKeyboardMarkup([["Записаться", "Частые вопросы"]], resize_keyboard=True)

# Частые вопросы
faq_text = """📌 *Частые вопросы*:

🏥 Часы работы:
Ежедневно с 8:00 до 20:00

📍 Адрес:
Челябинск, ул. Академика Королева, 3

📞 Телефон:
+7 (951) 255-05-77

💰 Стоимость услуг:
- Приём врача — 1000 ₽
- Стерилизация кошки — 5100 ₽
- Кастрация кота — 2700 ₽
- Чипирование — 1200 ₽
- Вакцинация кошки — от 2100 ₽

❗ Экстренно ночью:
— «Айболит», ул. Энтузиастов, 12, ☎ +7 (351) 123-45-67
— «Друг», пр-т Победы, 14, ☎ +7 (351) 765-43-21
"""

# /start
def start(update: Update, context: CallbackContext):
    update.message.reply_text("Здравствуйте! Я бот клиники АльфаВет 🐾", reply_markup=main_menu)

# Частые вопросы
def faq(update: Update, context: CallbackContext):
    update.message.reply_text(faq_text, parse_mode="Markdown")

# Запись
def record_start(update: Update, context: CallbackContext):
    update.message.reply_text("Введите ваше имя:")
    return NAME

def record_name(update: Update, context: CallbackContext):
    context.user_data["name"] = update.message.text
    update.message.reply_text("Введите ваш телефон:")
    return PHONE

def record_phone(update: Update, context: CallbackContext):
    context.user_data["phone"] = update.message.text
    update.message.reply_text("Введите кличку и вид питомца:")
    return PET

def record_pet(update: Update, context: CallbackContext):
    context.user_data["pet"] = update.message.text
    update.message.reply_text("Причина обращения:")
    return REASON

def record_reason(update: Update, context: CallbackContext):
    context.user_data["reason"] = update.message.text
    update.message.reply_text("Удобная дата и время:")
    return DATE

def record_date(update: Update, context: CallbackContext):
    context.user_data["date"] = update.message.text

    text = (
        f"📌 Новая заявка:\n"
        f"👤 Имя: {context.user_data['name']}\n"
        f"📞 Телефон: {context.user_data['phone']}\n"
        f"🐾 Питомец: {context.user_data['pet']}\n"
        f"📝 Причина: {context.user_data['reason']}\n"
        f"📅 Дата: {context.user_data['date']}"
    )

    context.bot.send_message(chat_id=ADMIN_ID, text=text)
    update.message.reply_text("Спасибо! Ваша заявка отправлена администратору 🐾", reply_markup=main_menu)
    return ConversationHandler.END

def cancel(update: Update, context: CallbackContext):
    update.message.reply_text("Запись отменена.", reply_markup=main_menu)
    return ConversationHandler.END

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    conv_handler = ConversationHandler(
        entry_points=[MessageHandler(Filters.regex("^(Записаться)$"), record_start)],
        states={
            NAME: [MessageHandler(Filters.text & ~Filters.command, record_name)],
            PHONE: [MessageHandler(Filters.text & ~Filters.command, record_phone)],
            PET: [MessageHandler(Filters.text & ~Filters.command, record_pet)],
            REASON: [MessageHandler(Filters.text & ~Filters.command, record_reason)],
            DATE: [MessageHandler(Filters.text & ~Filters.command, record_date)],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.regex("^(Частые вопросы)$"), faq))
    dp.add_handler(conv_handler)

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
