import streamlit as st


def apply_theme():
    st.markdown("""
    <style>
    /* === FONTS === */
    @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@300;400;500;600;700&display=swap');

    /* === CSS CUSTOM PROPERTIES === */
    :root {
        --primary: #667eea;
        --primary-dark: #5a6fd6;
        --primary-light: #eef0ff;
        --accent: #764ba2;
        --bg: #f7f8fc;
        --card: #ffffff;
        --text: #1a1a2e;
        --text-secondary: #6b7280;
        --text-muted: #9ca3af;
        --border: #e5e7eb;
        --success: #10b981;
        --danger: #ef4444;
        --warning: #f59e0b;
        --radius: 12px;
        --radius-sm: 8px;
        --shadow-sm: 0 1px 2px rgba(0,0,0,0.04);
        --shadow: 0 1px 3px rgba(0,0,0,0.06), 0 1px 2px rgba(0,0,0,0.04);
        --shadow-md: 0 4px 8px rgba(0,0,0,0.06), 0 2px 4px rgba(0,0,0,0.04);
        --shadow-lg: 0 10px 25px rgba(0,0,0,0.08), 0 4px 10px rgba(0,0,0,0.04);
    }

    /* === GLOBAL RESET === */
    html, body, [class*="css"] {
        font-family: 'Noto Sans SC', 'Microsoft YaHei', -apple-system, sans-serif !important;
    }

    .stApp {
        background: var(--bg);
    }

    /* === SIDEBAR === */
    [data-testid="stSidebar"] {
        background: #ffffff;
        border-right: 1px solid var(--border);
        box-shadow: none;
    }

    [data-testid="stSidebar"] section[data-testid="stSidebarContent"] {
        padding: 0 0.25rem;
    }

    /* Sidebar nav button: inactive */
    [data-testid="stSidebar"] button[kind="secondary"] {
        background: transparent !important;
        border: none !important;
        color: var(--text-secondary) !important;
        text-align: left !important;
        padding: 0.55rem 1rem !important;
        border-radius: var(--radius-sm) !important;
        font-weight: 500 !important;
        font-size: 0.92rem !important;
        transition: all 0.2s ease !important;
    }

    [data-testid="stSidebar"] button[kind="secondary"]:hover {
        background: var(--primary-light) !important;
        color: var(--primary) !important;
    }

    /* Sidebar nav button: active */
    [data-testid="stSidebar"] button[kind="primary"] {
        background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%) !important;
        border: none !important;
        color: #ffffff !important;
        text-align: left !important;
        padding: 0.55rem 1rem !important;
        border-radius: var(--radius-sm) !important;
        font-weight: 600 !important;
        font-size: 0.92rem !important;
        box-shadow: 0 2px 10px rgba(102,126,234,0.3) !important;
    }

    /* Sidebar logout button */
    [data-testid="stSidebar"] .sidebar-logout button {
        background: transparent !important;
        border: 1px solid var(--border) !important;
        color: var(--text-muted) !important;
        font-size: 0.82rem !important;
        padding: 0.35rem 0.75rem !important;
        border-radius: var(--radius-sm) !important;
        font-weight: 400 !important;
        transition: all 0.2s ease !important;
    }

    [data-testid="stSidebar"] .sidebar-logout button:hover {
        background: #fef2f2 !important;
        border-color: var(--danger) !important;
        color: var(--danger) !important;
        box-shadow: none !important;
        transform: none !important;
    }

    /* === GLOBAL BUTTON === */
    .stButton > button {
        border-radius: var(--radius-sm) !important;
        font-weight: 500 !important;
        font-family: 'Noto Sans SC', 'Microsoft YaHei', sans-serif !important;
        transition: all 0.2s ease !important;
    }

    .stButton > button:active {
        transform: translateY(0) !important;
    }

    /* === TEXT INPUT & TEXTAREA === */
    .stTextInput input,
    .stTextArea textarea {
        border-radius: var(--radius-sm) !important;
        border: 1px solid var(--border) !important;
        padding: 0.6rem 0.85rem !important;
        font-family: 'Noto Sans SC', 'Microsoft YaHei', sans-serif !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
    }

    .stTextInput input:focus,
    .stTextArea textarea:focus {
        border-color: var(--primary) !important;
        box-shadow: 0 0 0 3px rgba(102,126,234,0.12) !important;
    }

    /* === SELECT BOX === */
    [data-testid="stSelectbox"] {
        border-radius: var(--radius-sm) !important;
    }

    /* === TABS === */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0.25rem;
        border-bottom: 2px solid var(--border);
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: var(--radius-sm) var(--radius-sm) 0 0 !important;
        padding: 0.55rem 1.5rem !important;
        font-weight: 500 !important;
        font-family: 'Noto Sans SC', 'Microsoft YaHei', sans-serif !important;
        font-size: 0.95rem !important;
        margin-right: 0 !important;
    }

    .stTabs [aria-selected="true"] {
        color: var(--primary) !important;
        border-bottom: 2px solid var(--primary) !important;
    }

    /* === ALERT BOXES === */
    .stAlert {
        border-radius: var(--radius-sm) !important;
        border: none !important;
    }

    [data-testid="stInfo"] {
        background: #eff6ff !important;
        border-left: 3px solid #3b82f6 !important;
    }

    [data-testid="stSuccess"] {
        background: #f0fdf4 !important;
        border-left: 3px solid var(--success) !important;
    }

    [data-testid="stWarning"] {
        background: #fffbeb !important;
        border-left: 3px solid var(--warning) !important;
    }

    [data-testid="stError"] {
        background: #fef2f2 !important;
        border-left: 3px solid var(--danger) !important;
    }

    /* ================================================================
       COMPONENT CLASSES
       ================================================================ */

    /* --- HERO BANNER --- */
    .hero {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 16px;
        padding: 2.8rem 2rem;
        margin-bottom: 2rem;
        color: #ffffff;
        text-align: center;
        box-shadow: 0 8px 32px rgba(102,126,234,0.2);
    }

    .hero h1 {
        font-size: 2.4rem;
        font-weight: 700;
        margin: 0 0 0.5rem 0;
        letter-spacing: -0.02em;
        color: #ffffff;
    }

    .hero p {
        font-size: 1.05rem;
        opacity: 0.88;
        margin: 0;
        font-weight: 300;
    }

    /* --- POST CARD --- */
    .post-card {
        background: var(--card);
        border: 1px solid var(--border);
        border-radius: var(--radius);
        padding: 1.5rem 1.6rem;
        margin-bottom: 1rem;
        transition: all 0.25s ease;
        box-shadow: var(--shadow-sm);
    }

    .post-card:hover {
        box-shadow: var(--shadow-lg);
        transform: translateY(-2px);
        border-color: #d0d5f0;
    }

    .post-card-title {
        font-size: 1.22rem;
        font-weight: 600;
        color: var(--text);
        margin-bottom: 0.5rem;
        line-height: 1.5;
    }

    .post-card-meta {
        font-size: 0.84rem;
        color: var(--text-muted);
        margin-bottom: 0.7rem;
        display: flex;
        align-items: center;
        gap: 1.2rem;
        flex-wrap: wrap;
    }

    .post-card-summary {
        color: var(--text-secondary);
        line-height: 1.7;
        font-size: 0.94rem;
    }

    /* Post card "read more" link-style button */
    .card-read-btn button {
        background: transparent !important;
        border: none !important;
        color: var(--primary) !important;
        font-weight: 500 !important;
        padding: 0.25rem 0 !important;
        font-size: 0.9rem !important;
        transition: all 0.2s ease !important;
    }

    .card-read-btn button:hover {
        color: var(--primary-dark) !important;
        padding-left: 0.3rem !important;
        box-shadow: none !important;
        transform: none !important;
        border: none !important;
    }

    /* --- STAT BOX --- */
    .stat-box {
        text-align: center;
        padding: 0.9rem 0.4rem;
        background: var(--card);
        border-radius: var(--radius-sm);
        border: 1px solid var(--border);
        transition: all 0.2s ease;
    }

    .stat-box:hover {
        border-color: var(--primary);
        box-shadow: 0 2px 8px rgba(102,126,234,0.08);
    }

    .stat-number {
        font-size: 1.5rem;
        font-weight: 700;
        color: var(--primary);
        line-height: 1.3;
    }

    .stat-label {
        font-size: 0.75rem;
        color: var(--text-muted);
        margin-top: 0.15rem;
    }

    /* --- COMMENT --- */
    .comment-box {
        padding: 1rem 1.2rem;
        border-left: 3px solid var(--primary);
        background: #f9f9fb;
        border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
        margin-bottom: 0.75rem;
        transition: background 0.2s ease, border-color 0.2s ease;
    }

    .comment-box:hover {
        background: #f3f4f8;
        border-left-color: var(--accent);
    }

    .comment-user {
        font-weight: 600;
        color: var(--text);
        font-size: 0.9rem;
    }

    .comment-time {
        color: var(--text-muted);
        font-size: 0.75rem;
        margin-left: 0.5rem;
        font-weight: 400;
    }

    /* --- FOOTER --- */
    .footer {
        text-align: center;
        color: var(--text-muted);
        padding: 2.5rem 0 1.5rem 0;
        font-size: 0.82rem;
        border-top: 1px solid var(--border);
        margin-top: 2.5rem;
    }

    /* --- ARTICLE (post detail) --- */
    .article-title {
        font-size: 2rem;
        font-weight: 700;
        color: var(--text);
        line-height: 1.35;
        margin-bottom: 0.75rem;
    }

    .article-meta {
        display: flex;
        gap: 1.5rem;
        color: var(--text-muted);
        font-size: 0.9rem;
        padding-bottom: 1.25rem;
        border-bottom: 1px solid var(--border);
        flex-wrap: wrap;
    }

    .article-content {
        font-size: 1.05rem;
        line-height: 1.95;
        color: var(--text);
        padding: 2rem 0;
    }

    /* --- PAGINATION --- */
    .pagination-info {
        text-align: center;
        color: var(--text-muted);
        font-size: 0.9rem;
        padding-top: 0.4rem;
    }

    /* ================================================================
       UTILITY: BUTTON WRAPPERS
       ================================================================ */

    /* Primary (solid purple gradient) */
    .btn-primary button {
        background: linear-gradient(135deg, var(--primary), var(--accent)) !important;
        color: #fff !important;
        border: none !important;
        font-weight: 600 !important;
        box-shadow: 0 4px 14px rgba(102,126,234,0.3) !important;
    }

    .btn-primary button:hover {
        box-shadow: 0 6px 20px rgba(102,126,234,0.45) !important;
        transform: translateY(-2px) !important;
    }

    /* Outline (purple border, white bg) */
    .btn-outline button {
        background: #fff !important;
        color: var(--primary) !important;
        border: 1.5px solid var(--primary) !important;
        font-weight: 500 !important;
    }

    .btn-outline button:hover {
        background: var(--primary-light) !important;
    }

    /* Ghost (light bg) */
    .btn-ghost button {
        background: #f3f4f6 !important;
        color: var(--text-secondary) !important;
        border: none !important;
        font-weight: 500 !important;
    }

    .btn-ghost button:hover {
        background: #e5e7eb !important;
        color: var(--text) !important;
    }

    /* Danger outline */
    .btn-danger-outline button {
        background: #fff !important;
        color: var(--danger) !important;
        border: 1.5px solid var(--danger) !important;
    }

    .btn-danger-outline button:hover {
        background: #fef2f2 !important;
    }

    /* Danger solid */
    .btn-danger button {
        background: var(--danger) !important;
        color: #fff !important;
        border: none !important;
    }

    .btn-danger button:hover {
        background: #dc2626 !important;
    }

    /* --- CUSTOM SCROLLBAR --- */
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: transparent; }
    ::-webkit-scrollbar-thumb { background: #d1d5db; border-radius: 3px; }
    ::-webkit-scrollbar-thumb:hover { background: #9ca3af; }

    /* --- HR --- */
    hr {
        border: none;
        border-top: 1px solid var(--border);
        margin: 1.5rem 0;
    }
    </style>
    """, unsafe_allow_html=True)


def post_card(post):
    """Render a single post card."""
    st.markdown('<div class="post-card">', unsafe_allow_html=True)
    st.markdown(f'<div class="post-card-title">{post["title"]}</div>', unsafe_allow_html=True)

    author = post.get("author", "未知")
    view_count = post.get("view_count", 0)
    create_time = post.get("create_time", "")

    st.markdown(
        f'<div class="post-card-meta">'
        f'<span>👤 {author}</span>'
        f'<span>👁 {view_count} 阅读</span>'
        f'<span>📅 {create_time}</span>'
        f'</div>',
        unsafe_allow_html=True
    )

    summary = post.get("summary", "")
    if summary:
        st.markdown(f'<div class="post-card-summary">{summary}</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # "Read more" link
    with st.container():
        st.markdown('<div class="card-read-btn">', unsafe_allow_html=True)
        if st.button("阅读全文 →", key=f"read_{post['id']}"):
            st.session_state.view_post_id = post["id"]
            st.session_state.current_page = "post_detail"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)


def stats_bar(stats, is_personal=False):
    """Render a row of stat boxes."""
    if is_personal:
        labels = [
            ("我的文章", stats.get("total_posts", 0)),
            ("获浏览", stats.get("total_views", 0)),
            ("评论", stats.get("total_comments", 0)),
        ]
    else:
        labels = [
            ("文章", stats.get("total_posts", 0)),
            ("浏览", stats.get("total_views", 0)),
            ("用户", stats.get("total_users", 0)),
            ("评论", stats.get("total_comments", 0)),
        ]
    cols = st.columns(len(labels))
    for i, (label, value) in enumerate(labels):
        with cols[i]:
            st.markdown(
                f'<div class="stat-box">'
                f'<div class="stat-number">{value}</div>'
                f'<div class="stat-label">{label}</div>'
                f'</div>',
                unsafe_allow_html=True
            )


def comment_item(comment):
    """Render a single comment."""
    st.markdown('<div class="comment-box">', unsafe_allow_html=True)
    st.markdown(
        f'<div class="comment-user">{comment["username"]}'
        f'<span class="comment-time">{comment.get("create_time", "")}</span></div>',
        unsafe_allow_html=True
    )
    st.markdown(
        f'<div style="margin-top:6px;color:#444;line-height:1.65;">{comment["content"]}</div>',
        unsafe_allow_html=True
    )
    st.markdown('</div>', unsafe_allow_html=True)


def show_footer():
    """Render the page footer."""
    st.markdown(
        '<div class="footer">© 2026 个人博客 · Powered by Streamlit + Flask</div>',
        unsafe_allow_html=True
    )
