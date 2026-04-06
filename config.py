import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # Secret Key (required for sessions, CSRF, login)
    SECRET_KEY = os.getenv('SECRET_KEY')

    # Database Configuration (from .env)
    DB_HOST = os.getenv('DB_HOST')
    DB_USER = os.getenv('DB_USER')
    DB_PASSWORD = os.getenv('DB_PASSWORD')
    DB_NAME = os.getenv('DB_NAME')

    # SQLAlchemy Database URI
    SQLALCHEMY_DATABASE_URI = f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Session Configuration
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SECURE = False  # True only in production (HTTPS)
    SESSION_COOKIE_SAMESITE = 'Lax'
    PERMANENT_SESSION_LIFETIME = 3600  # 1 hour

    # File Upload Configuration
    UPLOAD_FOLDER = 'lms/static/uploads'
    MAX_CONTENT_LENGTH = 100 * 1024 * 1024  # 100 MB