import os
import logging
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    filters,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.environ["BOT_TOKEN"]


async def delete_service_messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Delete join/leave/pinned service messages."""
    message = update.message
    if message is None:
        return

    try:
        await message.delete()
        logger.info(
            f"Deleted service message in chat {message.chat.title} ({message.chat.id})"
        )
    except Exception as e:
        logger.warning(f"Could not delete message: {e}")


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # Фильтр на все системные сообщения
    service_filter = (
        filters.StatusUpdate.NEW_CHAT_MEMBERS
        | filters.StatusUpdate.LEFT_CHAT_MEMBER
        | filters.StatusUpdate.PINNED_MESSAGE
        | filters.StatusUpdate.NEW_CHAT_TITLE
        | filters.StatusUpdate.NEW_CHAT_PHOTO
        | filters.StatusUpdate.DELETE_CHAT_PHOTO
    )

    app.add_handler(MessageHandler(service_filter, delete_service_messages))

    logger.info("Bot started. Listening for service messages...")
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
