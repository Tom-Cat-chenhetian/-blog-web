import streamlit as st
from frontend.api_client import get_post, create_post, update_post


def go(page_name):
    st.session_state.current_page = page_name
    st.rerun()


def editor_page():
    # ---- Auth Guard ----
    if not st.session_state.get("token"):
        st.markdown("""
        <div class="hero">
            <h1>✏️ 写文章</h1>
            <p>分享你的想法，记录你的学习</p>
        </div>
        """, unsafe_allow_html=True)
        st.info("请先登录后再发布文章")
        col1, col2, col3 = st.columns([1, 1, 2])
        with col1:
            st.markdown('<div class="btn-primary">', unsafe_allow_html=True)
            if st.button("前往登录 →", key="editor_to_auth", use_container_width=True):
                go("auth")
            st.markdown('</div>', unsafe_allow_html=True)
        with col2:
            st.markdown('<div class="btn-outline">', unsafe_allow_html=True)
            if st.button("← 返回首页", key="editor_noauth_home", use_container_width=True):
                go("home")
            st.markdown('</div>', unsafe_allow_html=True)
        return

    try:
        # ---- Load existing post for editing ----
        edit_id = st.session_state.pop("edit_post_id", None)

        existing_post = None
        if edit_id:
            try:
                edit_id = int(edit_id)
                existing_post = get_post(edit_id)
                if existing_post.get("author") != st.session_state.user.get("username"):
                    st.error("无权编辑他人的文章")
                    if st.button("← 返回首页", key="editor_no_perm_home"):
                        go("home")
                    return
            except Exception as e:
                st.error(f"加载文章失败：{str(e)}")
                return

        is_edit = existing_post is not None

        # ---- Header ----
        st.markdown(f"# {'编辑文章' if is_edit else '发布新文章'}")

        # ---- Form ----
        title = st.text_input(
            "文章标题",
            value=existing_post["title"] if existing_post else "",
            placeholder="输入文章标题..."
        )

        summary = st.text_area(
            "文章摘要",
            value=existing_post.get("summary", "") if existing_post else "",
            placeholder="简要描述文章内容（可选）",
            height=80
        )

        content = st.text_area(
            "文章正文",
            value=existing_post["content"] if existing_post else "",
            placeholder="支持 Markdown 格式...",
            height=420
        )

        # ---- Actions ----
        col_action, col_preview = st.columns([1, 1])
        with col_preview:
            preview = st.checkbox("显示 Markdown 预览")

        submit_label = "更新文章" if is_edit else "发布文章"

        st.markdown('<div class="btn-primary">', unsafe_allow_html=True)
        if st.button(submit_label, use_container_width=True, key="submit_post"):
            if not title.strip():
                st.error("标题不能为空")
            elif not content.strip():
                st.error("正文不能为空")
            else:
                try:
                    if is_edit:
                        update_post(edit_id, title.strip(), content.strip(), summary.strip())
                        st.success("文章更新成功！")
                    else:
                        result = create_post(title.strip(), content.strip(), summary.strip())
                        st.success("文章发布成功！")
                        post_id = result["post"]["id"]
                        st.markdown('<div class="btn-outline">', unsafe_allow_html=True)
                        if st.button("查看文章 →", key=f"view_published_{post_id}"):
                            st.session_state.view_post_id = post_id
                            go("post_detail")
                        st.markdown('</div>', unsafe_allow_html=True)
                except Exception as e:
                    st.error(str(e))
        st.markdown('</div>', unsafe_allow_html=True)

        # ---- Preview ----
        if preview:
            st.markdown("---")
            st.markdown("### 预览")
            preview_text = content if content else "*（输入内容后可预览）*"
            st.markdown(preview_text)

        # ---- Footer Nav ----
        st.markdown("---")
        if st.button("← 返回首页", key="editor_bottom_home"):
            go("home")
    except Exception as e:
        st.error(f"页面加载异常：{str(e)}")
        if st.button("← 返回首页", key="editor_error_home"):
            go("home")
