import os
from dotenv import load_dotenv

load_dotenv()

API_ID = int(os.environ.get("API_ID", 32837042))
API_HASH = os.environ.get("API_HASH", "18d98cdfde1ca561d736bd4ed54f92ac")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "9046052933:AAGIohUeeG6drWJLiuQlOgG9HicLh29rxJI")
ADMIN_ID = int(os.environ.get("ADMIN_ID", 8292535792))
DATABASE_URL = os.environ.get("DATABASE_URL", "mongodb+srv://Ramzy:Ramzy@cluster0.od4yk.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
CHANNEL_ID = int(os.environ.get("CHANNEL_ID", -1006051673132))
SESSION_STRING = os.environ.get("SESSION_STRING", "")
BOT_NAME = os.environ.get("BOT_NAME", "Auto Filter Bot")
RESULTS_PER_PAGE = int(os.environ.get("RESULTS_PER_PAGE", 10))
