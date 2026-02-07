import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
    ABS_TOKEN = os.getenv("ABS_TOKEN")
    ABS_URL = os.getenv("ABS_URL", "https://books.ding.contact/")
    ABS_LIB_ID = os.getenv("ABS_LIB_ID", "51a873f4-f29a-407f-a32b-b70f7b7dc909")
    ABS_FOLDER_ID = os.getenv("ABS_FOLDER_ID", "e1732834-802b-4307-9a57-d0c8630723ad")
    OVERSEERR_URL = os.getenv("OVERSEERR_URL", "https://overseerr.ding.contact/")
    OVERSEERR_API_KEY = os.getenv("OVERSEERR_API_KEY")
    LEEROY_ID = int(os.getenv("LEEROY_ID", "51704009"))
    LOG_FILE = os.getenv("LOG_FILE", "telegram_bridge.log")
