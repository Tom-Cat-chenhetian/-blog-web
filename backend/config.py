import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE = os.path.join(BASE_DIR, 'blog.db')
SECRET_KEY = 'personal-blog-secret-key-2026'
FLASK_PORT = 5050
TOKEN_EXPIRY_DAYS = 7
