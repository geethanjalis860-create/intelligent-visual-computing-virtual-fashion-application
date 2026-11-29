import os
from dotenv import load_dotenv


# ==========================================
# BACKEND DIRECTORY
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# ==========================================
# LOAD .ENV
# ==========================================

ENV_PATH = os.path.join(
    BASE_DIR,
    ".env"
)

print("Looking for .env at:")
print(ENV_PATH)

print("Does .env exist?")
print(os.path.exists(ENV_PATH))

load_dotenv(ENV_PATH)


# ==========================================
# MYSQL CONFIGURATION
# ==========================================
# XAMPP MySQL configuration
# Default XAMPP MySQL port = 3306
# Default XAMPP root password = empty
# ==========================================

MYSQL_HOST = "127.0.0.1"
MYSQL_USER = "root"
MYSQL_PASSWORD = "root"
MYSQL_DB = "major_project"
MYSQL_PORT = 8889

# ==========================================
# REPLICATE API
# ==========================================

REPLICATE_API_TOKEN = os.getenv(
    "REPLICATE_API_TOKEN"
)

if REPLICATE_API_TOKEN:

    print(
        "Replicate API token loaded successfully."
    )

else:

    print(
        "WARNING: REPLICATE_API_TOKEN is NOT loaded."
    )