import uuid
from datetime import datetime, timedelta
from functools import wraps
from flask import request, jsonify
from backend.database import get_db
from backend.config import TOKEN_EXPIRY_DAYS


def generate_token(user_id):
    token = str(uuid.uuid4())
    expires_at = datetime.now() + timedelta(days=TOKEN_EXPIRY_DAYS)
    db = get_db()
    db.execute(
        'INSERT INTO sessions (user_id, token, expires_at) VALUES (?, ?, ?)',
        (user_id, token, expires_at.strftime('%Y-%m-%d %H:%M:%S'))
    )
    db.commit()
    db.close()
    return token


def validate_token(token):
    db = get_db()
    row = db.execute(
        '''SELECT s.*, u.id as uid, u.username, u.email
           FROM sessions s
           JOIN users u ON s.user_id = u.id
           WHERE s.token = ?''',
        (token,)
    ).fetchone()
    db.close()
    if not row:
        return None
    session = dict(row)
    if datetime.strptime(session['expires_at'], '%Y-%m-%d %H:%M:%S') < datetime.now():
        db = get_db()
        db.execute('DELETE FROM sessions WHERE token = ?', (token,))
        db.commit()
        db.close()
        return None
    return {'id': session['uid'], 'username': session['username'], 'email': session['email']}


def remove_token(token):
    db = get_db()
    db.execute('DELETE FROM sessions WHERE token = ?', (token,))
    db.commit()
    db.close()


def require_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get('Authorization', '')
        token = auth_header.replace('Bearer ', '') if auth_header.startswith('Bearer ') else ''
        if not token:
            return jsonify(code=401, msg='请先登录', data=None), 401
        user = validate_token(token)
        if not user:
            return jsonify(code=401, msg='登录已过期，请重新登录', data=None), 401
        request.current_user = user
        return f(*args, **kwargs)
    return decorated
