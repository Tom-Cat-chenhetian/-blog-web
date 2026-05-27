import streamlit as st
from frontend.api_client import get_posts, delete_post


def go(page_name):
    st.session_state.current_page = page_name
    st.rerun()


def my_posts_page():
    # ---- Auth Guard ----
    if not st.session_state.get("token"):
        st.markdown("""
        <div class="hero">
            <h1>📋 我的文章</h1>
            <p>管理你发布的所有文章</p>
        </div>
        """, unsafe_allow_html=True)
        st.info("请先登录后查看你的文章")
        col1, col2, col3 = st.columns([1, 1, 2])
        with col1:
            st.markdown('<div class="btn-primary">', unsafe_allow_html=True)
            if st.button("前往登录 →", key="myposts_to_auth", use_container_width=True):
                go("auth")
            st.markdown('</div>', unsafe_allow_html=True)
        with col2:
            st.markdown('<div class="btn-outline">', unsafe_allow_html=True)
            if st.button("← 返回首页", key="myposts_noauth_home", use_container_width=True):
                go("home")
            st.markdown('</div>', unsafe_allow_html=True)
        return

    try:
        user = st.session_state.user
        st.markdown("# 我的文章")
        st.markdown(f"你好，**{user['username']}**！这里是你发布的所有文章。")

        # ---- Load Posts ----
        try:
            result = get_posts(author_id=user["id"])
            posts = result.get("posts", [])
        except Exception as e:
            st.error(f"加载文章失败：{str(e)}")
            return

        if not posts:
            st.info("你还没有发布任何文章。")
            st.markdown('<div class="btn-primary">', unsafe_allow_html=True)
            if st.button("立即发布第一篇 →", key="myposts_to_editor", use_container_width=True):
                go("editor")
            st.markdown('</div>', unsafe_allow_html=True)
            return

        # ---- Post Table Header ----
        st.markdown("---")

        for post in posts:
            with st.container():
                row = st.columns([4, 2, 1, 1, 1])

                with row[0]:
                    st.markdown(f"**{post['title']}**")
                with row[1]:
                    st.markdown(
                        f'<span style="color:#9ca3af;font-size:0.85rem;">'
                        f'{post["create_time"]}</span>',
                        unsafe_allow_html=True
                    )
                with row[2]:
                    st.markdown(f'👁 {post["view_count"]}')
                with row[3]:
                    st.markdown('<div class="btn-outline">', unsafe_allow_html=True)
                    if st.button("编辑", key=f"edit_{post['id']}", use_container_width=True):
                        st.session_state.edit_post_id = post["id"]
                        go("editor")
                    st.markdown('</div>', unsafe_allow_html=True)
                with row[4]:
                    st.markdown('<div class="btn-danger-outline">', unsafe_allow_html=True)
                    if st.button("删除", key=f"del_{post['id']}", use_container_width=True):
                        st.session_state[f"confirm_delete_{post['id']}"] = True
                    st.markdown('</div>', unsafe_allow_html=True)

                # ---- Delete Confirmation ----
                if st.session_state.get(f"confirm_delete_{post['id']}"):
                    st.warning(f"确定要删除文章《{post['title']}》吗？此操作不可撤销。")
                    cc1, cc2, cc3 = st.columns([1, 1, 3])
                    with cc1:
                        st.markdown('<div class="btn-danger">', unsafe_allow_html=True)
                        if st.button("确认删除", key=f"confirm_{post['id']}"):
                            try:
                                delete_post(post["id"])
                                st.success("已删除")
                                st.session_state[f"confirm_delete_{post['id']}"] = False
                                st.rerun()
                            except Exception as e:
                                st.error(str(e))
                        st.markdown('</div>', unsafe_allow_html=True)
                    with cc2:
                        if st.button("取消", key=f"cancel_{post['id']}"):
                            st.session_state[f"confirm_delete_{post['id']}"] = False
                            st.rerun()

                st.markdown("---")

        if st.button("← 返回首页", key="myposts_bottom_home"):
            go("home")
    except Exception as e:
        st.error(f"页面加载异常：{str(e)}")
        if st.button("← 返回首页", key="myposts_error_home"):
            go("home")
