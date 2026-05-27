from backend.database import get_db


def create_post(title, content, author_id, summary=''):
    db = get_db()
    cursor = db.execute(
        'INSERT INTO posts (title, content, summary, author_id) VALUES (?, ?, ?, ?)',
        (title, content, summary, author_id)
    )
    db.commit()
    post_id = cursor.lastrowid
    post = db.execute('SELECT * FROM posts WHERE id = ?', (post_id,)).fetchone()
    db.close()
    return dict(post)


def get_post_by_id(post_id):
    db = get_db()
    post = db.execute('SELECT * FROM posts WHERE id = ?', (post_id,)).fetchone()
    db.close()
    return dict(post) if post else None


def get_posts(page=1, per_page=10, search=None, author_id=None):
    db = get_db()
    conditions = []
    params = []

    if search:
        conditions.append('p.title LIKE ?')
        params.append(f'%{search}%')

    if author_id:
        conditions.append('p.author_id = ?')
        params.append(author_id)

    where_clause = 'WHERE ' + ' AND '.join(conditions) if conditions else ''

    count_sql = f'SELECT COUNT(*) as cnt FROM posts p {where_clause}'
    total = db.execute(count_sql, params).fetchone()['cnt']

    offset = (page - 1) * per_page
    data_sql = f'''
        SELECT p.*, u.username as author_name
        FROM posts p
        JOIN users u ON p.author_id = u.id
        {where_clause}
        ORDER BY p.created_at DESC
        LIMIT ? OFFSET ?
    '''
    rows = db.execute(data_sql, params + [per_page, offset]).fetchall()
    posts = [dict(row) for row in rows]
    db.close()

    total_pages = (total + per_page - 1) // per_page
    return {
        'posts': posts,
        'total': total,
        'page': page,
        'per_page': per_page,
        'total_pages': total_pages
    }


def update_post(post_id, title, content, summary=''):
    db = get_db()
    db.execute(
        'UPDATE posts SET title = ?, content = ?, summary = ?, updated_at = datetime("now", "localtime") WHERE id = ?',
        (title, content, summary, post_id)
    )
    db.commit()
    post = db.execute('SELECT * FROM posts WHERE id = ?', (post_id,)).fetchone()
    db.close()
    return dict(post) if post else None


def delete_post(post_id):
    db = get_db()
    db.execute('DELETE FROM posts WHERE id = ?', (post_id,))
    db.commit()
    db.close()


def increment_view_count(post_id):
    db = get_db()
    db.execute('UPDATE posts SET view_count = view_count + 1 WHERE id = ?', (post_id,))
    db.commit()
    db.close()


def get_post_count():
    db = get_db()
    count = db.execute('SELECT COUNT(*) as cnt FROM posts').fetchone()['cnt']
    db.close()
    return count


def get_total_views():
    db = get_db()
    total = db.execute('SELECT COALESCE(SUM(view_count), 0) as total FROM posts').fetchone()['total']
    db.close()
    return total


def get_posts_by_author(author_id):
    db = get_db()
    rows = db.execute(
        'SELECT * FROM posts WHERE author_id = ? ORDER BY created_at DESC',
        (author_id,)
    ).fetchall()
    db.close()
    return [dict(row) for row in rows]
