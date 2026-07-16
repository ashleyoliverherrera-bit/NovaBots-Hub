from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8798240338:AAFtn9UDl7eqbpunKgRs1Oge43JBw-dhMZw"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "¡Hola! 👋 Bienvenido a NovaBots Hub 🐺"
    )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

print("NovaBots Hub está iniciado...")
app.run_polling()
