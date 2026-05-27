from flask import Blueprint, request, jsonify
from backend.database import get_db
from backend.models.post import (
    create_post, get_post_by_id, get_posts, get_posts_by_author,
    update_post, delete_post,
    increment_view_count, get_post_count, get_total_views
)
from backend.models.comment import get_comments_by_post, create_comment, get_comment_count
from backend.models.user import get_user_count
from backend.auth import require_auth

post_bp = Blueprint('post', __name__)


@post_bp.route('/api/posts', methods=['GET'])
def list_posts():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    search = request.args.get('search', None, type=str)
    author_id = request.args.get('author_id', None, type=int)

    result = get_posts(page=page, per_page=per_page, search=search, author_id=author_id)

    posts_data = []
    for post in result['posts']:
        posts_data.append({
            'id': post['id'],
            'title': post['title'],
            'summary': post.get('summary', ''),
            'author': post.get('author_name', ''),
            'view_count': post['view_count'],
            'create_time': post['created_at']
        })

    return jsonify(code=200, msg='获取文章列表成功', data={
        'posts': posts_data,
        'total': result['total'],
        'page': result['page'],
        'per_page': result['per_page'],
        'total_pages': result['total_pages']
    }), 200


@post_bp.route('/api/posts/<int:post_id>', methods=['GET'])
def get_post(post_id):
    post = get_post_by_id(post_id)
    if not post:
        return jsonify(code=404, msg='文章不存在', data=None), 404

    increment_view_count(post_id)

    from backend.models.user import get_user_by_id
    author = get_user_by_id(post['author_id'])
    comments = get_comments_by_post(post_id)

    comments_data = []
    for c in comments:
        comments_data.append({
            'id': c['id'],
            'username': c['username'],
            'content': c['content'],
            'create_time': c['created_at']
        })

    post_detail = {
        'id': post['id'],
        'title': post['title'],
        'content': post['content'],
        'summary': post.get('summary', ''),
        'author': author['username'] if author else '未知',
        'view_count': post['view_count'] + 1,
        'create_time': post['created_at'],
        'updated_at': post['updated_at'],
        'comments': comments_data
    }

    return jsonify(code=200, msg='获取文章详情成功', data=post_detail), 200


@post_bp.route('/api/posts', methods=['POST'])
@require_auth
def new_post():
    data = request.get_json()
    if not data:
        return jsonify(code=400, msg='请提供文章内容', data=None), 400

    title = data.get('title', '').strip()
    content = data.get('content', '').strip()
    summary = data.get('summary', '').strip()

    if not title or not content:
        return jsonify(code=400, msg='标题和内容不能为空', data=None), 400

    post = create_post(title, content, request.current_user['id'], summary)
    return jsonify(code=201, msg='文章发布成功', data={
        'post': {
            'id': post['id'],
            'title': post['title'],
            'content': post['content'],
            'summary': post.get('summary', ''),
            'author': request.current_user['username'],
            'view_count': 0,
            'create_time': post['created_at']
        }
    }), 201


@post_bp.route('/api/posts/<int:post_id>', methods=['PUT'])
@require_auth
def edit_post(post_id):
    post = get_post_by_id(post_id)
    if not post:
        return jsonify(code=404, msg='文章不存在', data=None), 404
    if post['author_id'] != request.current_user['id']:
        return jsonify(code=403, msg='无权编辑他人的文章', data=None), 403

    data = request.get_json()
    title = data.get('title', '').strip()
    content = data.get('content', '').strip()
    summary = data.get('summary', '').strip()

    if not title or not content:
        return jsonify(code=400, msg='标题和内容不能为空', data=None), 400

    updated = update_post(post_id, title, content, summary)
    return jsonify(code=200, msg='文章更新成功', data={
        'post': {
            'id': updated['id'],
            'title': updated['title'],
            'content': updated['content'],
            'summary': updated.get('summary', ''),
            'view_count': updated['view_count'],
            'create_time': updated['created_at'],
            'updated_at': updated['updated_at']
        }
    }), 200


@post_bp.route('/api/posts/<int:post_id>', methods=['DELETE'])
@require_auth
def remove_post(post_id):
    post = get_post_by_id(post_id)
    if not post:
        return jsonify(code=404, msg='文章不存在', data=None), 404
    if post['author_id'] != request.current_user['id']:
        return jsonify(code=403, msg='无权删除他人的文章', data=None), 403

    delete_post(post_id)
    return jsonify(code=200, msg='文章已删除', data=None), 200


@post_bp.route('/api/stats', methods=['GET'])
def get_stats():
    return jsonify(code=200, msg='success', data={
        'total_posts': get_post_count(),
        'total_views': get_total_views(),
        'total_users': get_user_count(),
        'total_comments': get_comment_count()
    }), 200


@post_bp.route('/api/my-stats', methods=['GET'])
@require_auth
def get_my_stats():
    user_id = request.current_user['id']
    my_posts = get_posts_by_author(user_id)
    total_posts = len(my_posts)
    total_views = sum(p['view_count'] for p in my_posts)

    db = get_db()
    comment_count = db.execute(
        'SELECT COUNT(*) as cnt FROM comments WHERE user_id = ?', (user_id,)
    ).fetchone()['cnt']
    db.close()

    return jsonify(code=200, msg='success', data={
        'total_posts': total_posts,
        'total_views': total_views,
        'total_comments': comment_count,
    }), 200
