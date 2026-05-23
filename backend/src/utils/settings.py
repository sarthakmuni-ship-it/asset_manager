import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    DB_CONNECTION = os.getenv("DB_CONNECTION")
    SECRET_KEY = os.getenv("SECRET_KEY")
    ALGORITHM = os.getenv("ALGORITHM", "HS256")
    EXP_TIME = int(os.getenv("EXP_TIME", 60))

settings = Settings()