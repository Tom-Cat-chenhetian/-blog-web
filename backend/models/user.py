from werkzeug.security import generate_password_hash, check_password_hash
from backend.database import get_db


def create_user(username, email, password):
    db = get_db()
    password_hash = generate_password_hash(password, method='pbkdf2:sha256')
    try:
        cursor = db.execute(
            'INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)',
            (username, email, password_hash)
        )
        db.commit()
        user_id = cursor.lastrowid
        user = db.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
        return dict(user)
    except Exception as e:
        db.close()
        raise e
    finally:
        if db:
            db.close()


def get_user_by_id(user_id):
    db = get_db()
    user = db.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    db.close()
    return dict(user) if user else None


def get_user_by_username(username):
    db = get_db()
    user = db.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
    db.close()
    return dict(user) if user else None


def get_user_by_email(email):
    db = get_db()
    user = db.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
    db.close()
    return dict(user) if user else None


def verify_password(username, password):
    db = get_db()
    user = db.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
    db.close()
    if user and check_password_hash(user['password_hash'], password):
        return dict(user)
    return None


def get_user_count():
    db = get_db()
    count = db.execute('SELECT COUNT(*) as cnt FROM users').fetchone()['cnt']
    db.close()
    return count
