import os
from dotenv import load_dotenv
from pathlib import Path

# load file .env
env_path = Path('.') / '.env'
load_dotenv(env_path)

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
