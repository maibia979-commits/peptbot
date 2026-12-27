import logging
import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

CHANNEL_URL = "https://t.me/peptidestore_e"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
  if not update.message:
    return

  keyboard = [[InlineKeyboardButton("👉 Join Channel", url=CHANNEL_URL)]]
  reply_markup = InlineKeyboardMarkup(keyboard)

  await update.message.reply_text(
      "Welcome! Tap the button below to go straight to the channel:",
      reply_markup=reply_markup,
  )


def main() -> None:
  token = os.getenv("BOT_TOKEN")
  if not token:
    raise ValueError("BOT_TOKEN environment variable is missing.")

  application = Application.builder().token(token).build()
  application.add_handler(CommandHandler("start", start))

  logger.info("Bot @Pept_67bot started successfully.")
  application.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
  main()
