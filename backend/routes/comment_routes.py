from flask import Blueprint, request, jsonify
from backend.models.post import get_post_by_id
from backend.models.comment import create_comment
from backend.auth import require_auth

comment_bp = Blueprint('comment', __name__)


@comment_bp.route('/api/posts/<int:post_id>/comments', methods=['POST'])
@require_auth
def add_comment(post_id):
    post = get_post_by_id(post_id)
    if not post:
        return jsonify(code=404, msg='文章不存在', data=None), 404

    data = request.get_json()
    content = data.get('content', '').strip()
    if not content:
        return jsonify(code=400, msg='评论内容不能为空', data=None), 400

    comment = create_comment(post_id, request.current_user['id'], content)
    return jsonify(code=201, msg='评论成功', data={
        'comment': {
            'id': comment['id'],
            'username': comment['username'],
            'content': comment['content'],
            'create_time': comment['created_at']
        }
    }), 201
