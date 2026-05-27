import streamlit as st
from frontend.api_client import get_post, add_comment
from frontend.components import comment_item


def go(page_name):
    st.session_state.current_page = page_name
    st.rerun()


def post_detail_page():
    try:
        # ---- Read post ID from session ----
        post_id = st.session_state.pop("view_post_id", None)

        if not post_id:
            st.markdown("""
            <div class="hero">
                <h1>📖 文章阅读</h1>
                <p>从首页点击任意文章即可开始阅读</p>
            </div>
            """, unsafe_allow_html=True)
            st.info("请从首页点击一篇文章来阅读。")
            st.markdown('<div class="btn-outline">', unsafe_allow_html=True)
            if st.button("← 返回首页", key="detail_no_id_home", use_container_width=True):
                go("home")
            st.markdown('</div>', unsafe_allow_html=True)
            return

        try:
            post_id = int(post_id)
        except ValueError:
            st.error("无效的文章ID")
            if st.button("← 返回首页", key="detail_bad_id_home"):
                go("home")
            return

        # ---- Load Post ----
        try:
            post = get_post(post_id)
        except Exception as e:
            st.error(f"加载文章失败：{str(e)}")
            if st.button("← 返回首页", key="detail_load_fail_home"):
                go("home")
            return

        # ---- Article Header ----
        st.markdown(f'<div class="article-title">{post["title"]}</div>', unsafe_allow_html=True)
        st.markdown(
            f'<div class="article-meta">'
            f'<span>👤 <b>{post["author"]}</b></span>'
            f'<span>👁 {post["view_count"]} 阅读</span>'
            f'<span>📅 {post["create_time"]}</span>'
            f'</div>',
            unsafe_allow_html=True
        )

        # ---- Article Content ----
        st.markdown(f'<div class="article-content">{post.get("content", "")}</div>',
                    unsafe_allow_html=True)

        st.markdown("---")

        # ---- Comments Section ----
        st.markdown("## 评论")

        comments = post.get("comments", [])
        if comments:
            for c in comments:
                comment_item(c)
        else:
            st.info("暂无评论，来发表第一条评论吧！")

        # ---- Add Comment ----
        if st.session_state.get("token"):
            st.markdown("### 发表评论")
            comment_text = st.text_area(
                "评论内容", placeholder="写下你的想法...",
                label_visibility="collapsed", key="comment_input"
            )
            st.markdown('<div class="btn-primary">', unsafe_allow_html=True)
            if st.button("发表评论", key="submit_comment"):
                if not comment_text.strip():
                    st.error("评论内容不能为空")
                else:
                    try:
                        add_comment(post_id, comment_text.strip())
                        st.success("评论成功！")
                        st.rerun()
                    except Exception as e:
                        st.error(str(e))
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.info("请先登录后再发表评论")

        # ---- Footer Nav ----
        st.markdown("---")
        if st.button("← 返回首页", key="detail_bottom_home"):
            go("home")
    except Exception as e:
        st.error(f"页面加载异常：{str(e)}")
        if st.button("← 返回首页", key="detail_error_home"):
            go("home")
