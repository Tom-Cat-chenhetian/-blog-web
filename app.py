import threading
import streamlit as st
from werkzeug.serving import make_server
from backend.app import create_app
from backend.config import FLASK_PORT


def start_flask():
    app = create_app()
    server = make_server('127.0.0.1', FLASK_PORT, app)
    server.serve_forever()


# Start Flask in a background daemon thread
if "flask_started" not in st.session_state:
    flask_thread = threading.Thread(target=start_flask, daemon=True)
    flask_thread.start()
    st.session_state.flask_started = True

# Page config
st.set_page_config(
    page_title="个人博客",
    page_icon="✏️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if "token" not in st.session_state:
    st.session_state.token = None
if "user" not in st.session_state:
    st.session_state.user = None
if "current_page" not in st.session_state:
    st.session_state.current_page = "home"

# Apply global theme
from frontend.components import apply_theme
apply_theme()

# ============================================
# SIDEBAR
# ============================================
with st.sidebar:

    # ---- Brand ----
    st.markdown("""
    <div style="padding: 1.6rem 0.8rem 0.8rem 0.8rem; text-align: center;">
        <div style="font-size: 1.4rem; font-weight: 700;
                    background: linear-gradient(135deg, #667eea, #764ba2);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                    background-clip: text;">
            ✏️ 个人博客
        </div>
        <div style="font-size: 0.78rem; color: #9ca3af; margin-top: 0.2rem;">
            记录 · 分享 · 成长
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # ---- Navigation ----
    st.markdown("""
    <p style="font-size:0.72rem; color:#9ca3af; text-transform:uppercase;
              letter-spacing:0.06em; padding:0 0.5rem; margin:0 0 0.4rem 0;">
        导航
    </p>
    """, unsafe_allow_html=True)

    current = st.session_state.current_page

    if st.button("🏠  首页", use_container_width=True, key="nav_home",
                 type="primary" if current == "home" else "secondary"):
        st.session_state.current_page = "home"
        st.session_state.pop("view_post_id", None)
        st.session_state.pop("edit_post_id", None)
        st.rerun()

    if st.button("✏️  写文章", use_container_width=True, key="nav_editor",
                 type="primary" if current == "editor" else "secondary"):
        st.session_state.current_page = "editor"
        st.rerun()

    if st.button("📋  我的文章", use_container_width=True, key="nav_myposts",
                 type="primary" if current == "my_posts" else "secondary"):
        st.session_state.current_page = "my_posts"
        st.rerun()

    if not st.session_state.token:
        if st.button("🔑  登录 / 注册", use_container_width=True, key="nav_auth",
                     type="primary" if current == "auth" else "secondary"):
            st.session_state.current_page = "auth"
            st.rerun()

    st.markdown("---")

    # ---- User Section ----
    if st.session_state.user:
        st.markdown(f"""
        <div style="padding:0.3rem 0.5rem 0.5rem 0.5rem;">
            <div style="display:flex; align-items:center; gap:0.4rem;">
                <div style="width:32px; height:32px; border-radius:50%;
                            background:linear-gradient(135deg, #667eea, #764ba2);
                            display:flex; align-items:center; justify-content:center;
                            color:#fff; font-weight:700; font-size:0.9rem;">
                    {st.session_state.user['username'][0].upper()}
                </div>
                <div>
                    <div style="font-weight:600; font-size:0.9rem; color:#1a1a2e;">
                        {st.session_state.user['username']}
                    </div>
                    <div style="font-size:0.72rem; color:#9ca3af;">已登录</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        with st.container():
            st.markdown('<div class="sidebar-logout">', unsafe_allow_html=True)
            if st.button("退出登录", use_container_width=True, key="sidebar_logout"):
                try:
                    from frontend.api_client import logout
                    logout()
                except Exception:
                    pass
                st.session_state.token = None
                st.session_state.user = None
                st.session_state.current_page = "home"
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

    # ---- Sidebar Stats ----
    st.markdown("---")
    try:
        from frontend.api_client import get_stats, get_my_stats
        from frontend.components import stats_bar

        if st.session_state.get("token"):
            stats = get_my_stats()
            label = "我的统计"
        else:
            stats = get_stats()
            label = "站点统计"
        st.markdown(f"### {label}")
        stats_bar(stats, is_personal=bool(st.session_state.get("token")))
    except Exception:
        pass


# ============================================
# PAGE ROUTING
# ============================================
from views.home import home_page
from views.auth import auth_page
from views.post_detail import post_detail_page
from views.editor import editor_page
from views.my_posts import my_posts_page

page = st.session_state.current_page

try:
    if page == "home":
        home_page()
    elif page == "post_detail":
        post_detail_page()
    elif page == "editor":
        editor_page()
    elif page == "my_posts":
        my_posts_page()
    elif page == "auth":
        auth_page()
    else:
        st.session_state.current_page = "home"
        st.rerun()
except Exception as e:
    st.error(f"页面加载出错：{str(e)}")
    st.info("请尝试返回首页或刷新页面。")
    st.markdown('<div class="btn-outline">', unsafe_allow_html=True)
    if st.button("← 返回首页", key="route_error_home", use_container_width=True):
        st.session_state.current_page = "home"
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)
