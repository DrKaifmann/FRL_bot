from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes, CallbackQueryHandler

# ←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←
# СЮДА ВСТАВЬ СВОЙ ТОКЕН ОТ @BotFather
TOKEN = "8598951145:AAHn1k2fTkcVKLlGD7AjHs-4YNqMx71laTE"
# ←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🎰 PLAY NOW 🎰", callback_data="open_game")]
    ])

    await update.message.reply_text(
        "🎰 <b>First Real Lottery</b>\n\n"
        "The fairest lottery in Telegram\n"
        "Draws every 5 minutes • Instant payouts\n\n"
        "Ready to hit the jackpot?",
        parse_mode="HTML",
        reply_markup=keyboard
    )

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == "open_game":
        await query.edit_message_text(
            "🎲 Game started!\n\nYour balance: 1000 coins\nWhat do you want to do?",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("Buy Ticket", callback_data="buy")],
                [InlineKeyboardButton("My Tickets", callback_data="tickets")]
            ])
        )

# Запуск бота
app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_click))

print("Бот запущен! Нажми Ctrl+C чтобы остановить")
app.run_polling()