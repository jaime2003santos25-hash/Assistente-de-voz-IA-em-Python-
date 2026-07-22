from dotenv import load_dotenv
import os

load_dotenv()

GEMINI_API_KEY = os.getenv(
    "GEMINI_API_KEY"
)

MODEL = "gemini-3.5-flash-lite"

VOICE = "pt-BR-FranciscaNeural"

LOG_FILE = "logs/assistente.log"