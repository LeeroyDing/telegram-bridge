import logging
import nest_asyncio
from telegram.ext import ApplicationBuilder, MessageHandler, filters, CommandHandler
from .config import Config
from .handlers.message_handler import handle_message
from .handlers.media_handler import handle_photo, handle_document

# Apply nest_asyncio to allow nested event loops
nest_asyncio.apply()

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO,
    handlers=[
        logging.FileHandler(Config.LOG_FILE),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def main():
    logger.info("Starting Production Telegram Bridge with nest_asyncio...")
    
    if not Config.TELEGRAM_BOT_TOKEN:
        logger.error("TELEGRAM_BOT_TOKEN not found in environment!")
        return

    app = ApplicationBuilder().token(Config.TELEGRAM_BOT_TOKEN).build()
    
    # Add handlers
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    app.add_handler(MessageHandler(filters.Document.ALL | filters.AUDIO, handle_document))
    app.add_handler(CommandHandler("note", handle_message))
    
    logger.info("Handlers registered. Starting polling...")
    app.run_polling()

if __name__ == '__main__':
    main()
