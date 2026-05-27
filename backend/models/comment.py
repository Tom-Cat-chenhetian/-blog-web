from backend.database import get_db


def create_comment(post_id, user_id, content):
    db = get_db()
    cursor = db.execute(
        'INSERT INTO comments (post_id, user_id, content) VALUES (?, ?, ?)',
        (post_id, user_id, content)
    )
    db.commit()
    comment_id = cursor.lastrowid
    comment = db.execute(
        'SELECT c.*, u.username FROM comments c JOIN users u ON c.user_id = u.id WHERE c.id = ?',
        (comment_id,)
    ).fetchone()
    db.close()
    return dict(comment)


def get_comments_by_post(post_id):
    db = get_db()
    rows = db.execute(
        '''SELECT c.*, u.username
           FROM comments c
           JOIN users u ON c.user_id = u.id
           WHERE c.post_id = ?
           ORDER BY c.created_at ASC''',
        (post_id,)
    ).fetchall()
    db.close()
    return [dict(row) for row in rows]


def get_comment_count():
    db = get_db()
    count = db.execute('SELECT COUNT(*) as cnt FROM comments').fetchone()['cnt']
    db.close()
    return count
