import streamlit as st
from frontend.api_client import register, login


def go(page_name):
    st.session_state.current_page = page_name
    st.rerun()


def auth_page():
    # ---- Already logged in ----
    if st.session_state.get("token"):
        username = st.session_state.user.get('username', '')
        st.markdown("""
        <div style="max-width:440px; margin:3rem auto; text-align:center;">
        """, unsafe_allow_html=True)
        st.success(f"您已登录：**{username}**")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="btn-danger-outline">', unsafe_allow_html=True)
        if st.button("退出登录", use_container_width=True):
            try:
                from frontend.api_client import logout
                logout()
            except Exception:
                pass
            st.session_state.token = None
            st.session_state.user = None
            go("home")
        st.markdown('</div>', unsafe_allow_html=True)
        return

    # ---- Auth Tabs ----
    st.markdown('<div class="main-header">账号</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="sub-header">登录以管理你的文章和评论</div>',
        unsafe_allow_html=True
    )

    _, center_col, _ = st.columns([1, 2, 1])
    with center_col:
        tab1, tab2 = st.tabs(["登录", "注册"])

        # ======== LOGIN ========
        with tab1:
            st.markdown("### 欢迎回来")
            login_username = st.text_input(
                "用户名", placeholder="请输入用户名",
                key="login_username"
            )
            login_password = st.text_input(
                "密码", type="password", placeholder="请输入密码",
                key="login_password"
            )

            st.markdown('<div class="btn-primary">', unsafe_allow_html=True)
            if st.button("登 录", use_container_width=True, key="login_btn"):
                if not login_username or not login_password:
                    st.error("请输入用户名和密码")
                else:
                    try:
                        data = login(login_username, login_password)
                        st.session_state.token = data["token"]
                        st.session_state.user = data["user"]
                        st.success(f"登录成功！欢迎回来，**{data['user']['username']}**")
                        go("home")
                    except Exception as e:
                        st.error(str(e))
            st.markdown('</div>', unsafe_allow_html=True)

        # ======== REGISTER ========
        with tab2:
            st.markdown("### 创建账号")
            reg_username = st.text_input(
                "用户名", placeholder="至少2个字符",
                key="reg_username"
            )
            reg_email = st.text_input(
                "邮箱", placeholder="请输入邮箱地址",
                key="reg_email"
            )
            reg_password = st.text_input(
                "密码", type="password", placeholder="至少6个字符",
                key="reg_password"
            )
            reg_password2 = st.text_input(
                "确认密码", type="password", placeholder="再次输入密码",
                key="reg_password2"
            )

            st.markdown('<div class="btn-primary">', unsafe_allow_html=True)
            if st.button("注 册", use_container_width=True, key="reg_btn"):
                if not reg_username or not reg_email or not reg_password:
                    st.error("请填写所有字段")
                elif len(reg_username) < 2:
                    st.error("用户名至少2个字符")
                elif len(reg_password) < 6:
                    st.error("密码至少6个字符")
                elif reg_password != reg_password2:
                    st.error("两次密码输入不一致")
                else:
                    try:
                        register(reg_username, reg_email, reg_password)
                        st.success("注册成功！正在自动登录...")
                        data = login(reg_username, reg_password)
                        st.session_state.token = data["token"]
                        st.session_state.user = data["user"]
                        st.success(f"欢迎加入，**{data['user']['username']}**！")
                        go("home")
                    except Exception as e:
                        st.error(str(e))
            st.markdown('</div>', unsafe_allow_html=True)
