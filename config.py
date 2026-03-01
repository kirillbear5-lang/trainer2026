import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-prod')
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'postgresql://localhost/trainer')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Fix for Railway PostgreSQL URL (postgres:// -> postgresql://)
    if SQLALCHEMY_DATABASE_URI and SQLALCHEMY_DATABASE_URI.startswith('postgres://'):
        SQLALCHEMY_DATABASE_URI = SQLALCHEMY_DATABASE_URI.replace('postgres://', 'postgresql://', 1)
    
    # Code runner settings
    CODE_EXECUTION_TIMEOUT = 5  # seconds
    CODE_EXECUTION_MEMORY_LIMIT = 64 * 1024 * 1024  # 64MB
    ALLOWED_LANGUAGES = ['python', 'javascript']
