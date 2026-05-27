from flask import Blueprint, request, jsonify
from backend.models.user import create_user, get_user_by_username, get_user_by_email, verify_password
from backend.auth import generate_token, remove_token, require_auth

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/api/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    if not data:
        return jsonify(code=400, msg='请提供注册信息', data=None), 400

    username = data.get('username', '').strip()
    email = data.get('email', '').strip()
    password = data.get('password', '').strip()

    if not username or not email or not password:
        return jsonify(code=400, msg='用户名、邮箱和密码不能为空', data=None), 400
    if len(username) < 2:
        return jsonify(code=400, msg='用户名至少2个字符', data=None), 400
    if len(password) < 6:
        return jsonify(code=400, msg='密码至少6个字符', data=None), 400

    if get_user_by_username(username):
        return jsonify(code=400, msg='用户名已存在', data=None), 400
    if get_user_by_email(email):
        return jsonify(code=400, msg='邮箱已被注册', data=None), 400

    try:
        user = create_user(username, email, password)
        return jsonify(code=201, msg='注册成功', data={
            'user': {
                'id': user['id'],
                'username': user['username'],
                'email': user['email'],
                'created_at': user['created_at']
            }
        }), 201
    except Exception as e:
        return jsonify(code=500, msg=f'注册失败：{str(e)}', data=None), 500


@auth_bp.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data:
        return jsonify(code=400, msg='请提供登录信息', data=None), 400

    username = data.get('username', '').strip()
    password = data.get('password', '').strip()

    if not username or not password:
        return jsonify(code=400, msg='用户名和密码不能为空', data=None), 400

    user = verify_password(username, password)
    if not user:
        return jsonify(code=401, msg='用户名或密码错误', data=None), 401

    token = generate_token(user['id'])
    return jsonify(code=200, msg='登录成功', data={
        'token': token,
        'user': {
            'id': user['id'],
            'username': user['username'],
            'email': user['email']
        }
    }), 200


@auth_bp.route('/api/auth/logout', methods=['POST'])
@require_auth
def logout():
    auth_header = request.headers.get('Authorization', '')
    token = auth_header.replace('Bearer ', '')
    remove_token(token)
    return jsonify(code=200, msg='已退出登录', data=None), 200


@auth_bp.route('/api/auth/me', methods=['GET'])
@require_auth
def me():
    return jsonify(code=200, msg='Token有效', data={
        'user': request.current_user
    }), 200
