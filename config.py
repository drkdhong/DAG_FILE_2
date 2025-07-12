# config.py
class Config:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///dags.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = 'your_secret_key_here'  # 반드시 안전하게 바꿀 것