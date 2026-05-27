import streamlit as st
from frontend.api_client import get_posts
from frontend.components import post_card, show_footer


def go(page_name):
    st.session_state.current_page = page_name
    st.rerun()


def home_page():
    # ---- Hero Banner ----
    st.markdown("""
    <div class="hero">
        <h1>个人博客</h1>
        <p>分享技术心得，记录学习点滴</p>
    </div>
    """, unsafe_allow_html=True)

    # ---- Quick Actions (logged in only) ----
    if st.session_state.get("token"):
        c1, c2 = st.columns(2)
        with c1:
            st.markdown('<div class="btn-primary">', unsafe_allow_html=True)
            if st.button("✏️  写文章", use_container_width=True, key="home_write"):
                st.session_state.pop("edit_post_id", None)
                go("editor")
            st.markdown('</div>', unsafe_allow_html=True)
        with c2:
            st.markdown('<div class="btn-outline">', unsafe_allow_html=True)
            if st.button("📋  我的文章", use_container_width=True, key="home_myposts"):
                go("my_posts")
            st.markdown('</div>', unsafe_allow_html=True)

    # ---- Search & Filters ----
    col_search, col_perpage = st.columns([4, 1])
    with col_search:
        search = st.text_input(
            "搜索文章", placeholder="输入关键词搜索...",
            label_visibility="collapsed"
        )
    with col_perpage:
        per_page = st.selectbox(
            "每页显示", [5, 10, 15], index=1,
            label_visibility="visible"
        )

    if "page" not in st.session_state:
        st.session_state.page = 1

    # ---- Post List ----
    try:
        result = get_posts(
            page=st.session_state.page,
            per_page=per_page,
            search=search if search else None
        )
        posts = result.get("posts", [])
        total_pages = result.get("total_pages", 1)
        total = result.get("total", 0)

        if search:
            st.markdown(f'<p style="color:#6b7280;font-size:0.9rem;">'
                        f'搜索 "<b>{search}</b>" 找到 {total} 篇文章</p>',
                        unsafe_allow_html=True)

        if not posts:
            if search:
                st.info("没有找到匹配的文章，试试其他关键词。")
            else:
                st.info("暂无文章，快来发布第一篇吧！")
                if not st.session_state.get("token"):
                    st.markdown("请先登录后再发布文章。")
        else:
            for post in posts:
                post_card(post)

        # ---- Pagination ----
        if total_pages > 1:
            col_prev, col_info, col_next = st.columns([1, 2, 1])
            with col_prev:
                if st.session_state.page > 1:
                    if st.button("← 上一页", key="prev_page"):
                        st.session_state.page -= 1
                        st.rerun()
            with col_info:
                st.markdown(
                    f'<div class="pagination-info">'
                    f'第 {st.session_state.page} / {total_pages} 页</div>',
                    unsafe_allow_html=True
                )
            with col_next:
                if st.session_state.page < total_pages:
                    if st.button("下一页 →", key="next_page"):
                        st.session_state.page += 1
                        st.rerun()

    except Exception:
        st.warning("正在连接后端服务，请稍候...")

    show_footer()
