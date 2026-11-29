import os

APP_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(APP_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# Set these in environment variables for development.
# Do not publish API keys or commit them to source control.
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

# Local endpoint should be reachable from the Android device.
# Example: http://192.168.1.20:1234/v1 for a compatible LAN model server.
LOCAL_BASE_URL = os.getenv("JARVIS_LOCAL_BASE_URL", "http://127.0.0.1:1234/v1")
LOCAL_MODEL = os.getenv("JARVIS_LOCAL_MODEL", "local-model")
DB_PATH = os.path.join(DATA_DIR, "jarvis_memory.sqlite3")
