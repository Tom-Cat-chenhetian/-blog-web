import requests
import streamlit as st

BASE_URL = "http://127.0.0.1:5050"


def _headers():
    h = {"Content-Type": "application/json"}
    token = st.session_state.get("token")
    if token:
        h["Authorization"] = f"Bearer {token}"
    return h


def _handle(response):
    try:
        body = response.json()
    except Exception:
        raise Exception(f"服务器响应异常 (HTTP {response.status_code})")
    if body.get("code") not in (200, 201):
        raise Exception(body.get("msg", "未知错误"))
    return body.get("data")


# ---- Auth ----
def register(username, email, password):
    r = requests.post(f"{BASE_URL}/api/auth/register",
                      json={"username": username, "email": email, "password": password},
                      timeout=10)
    return _handle(r)


def login(username, password):
    r = requests.post(f"{BASE_URL}/api/auth/login",
                      json={"username": username, "password": password},
                      timeout=10)
    return _handle(r)


def logout():
    r = requests.post(f"{BASE_URL}/api/auth/logout", headers=_headers(), timeout=10)
    return _handle(r)


def get_me():
    r = requests.get(f"{BASE_URL}/api/auth/me", headers=_headers(), timeout=10)
    return _handle(r)


# ---- Posts ----
def get_posts(page=1, per_page=10, search=None, author_id=None):
    params = {"page": page, "per_page": per_page}
    if search:
        params["search"] = search
    if author_id:
        params["author_id"] = author_id
    r = requests.get(f"{BASE_URL}/api/posts", params=params, timeout=10)
    return _handle(r)


def get_post(post_id):
    r = requests.get(f"{BASE_URL}/api/posts/{post_id}", timeout=10)
    return _handle(r)


def create_post(title, content, summary=""):
    r = requests.post(f"{BASE_URL}/api/posts",
                      json={"title": title, "content": content, "summary": summary},
                      headers=_headers(), timeout=10)
    return _handle(r)


def update_post(post_id, title, content, summary=""):
    r = requests.put(f"{BASE_URL}/api/posts/{post_id}",
                     json={"title": title, "content": content, "summary": summary},
                     headers=_headers(), timeout=10)
    return _handle(r)


def delete_post(post_id):
    r = requests.delete(f"{BASE_URL}/api/posts/{post_id}", headers=_headers(), timeout=10)
    return _handle(r)


# ---- Comments ----
def add_comment(post_id, content):
    r = requests.post(f"{BASE_URL}/api/posts/{post_id}/comments",
                      json={"content": content},
                      headers=_headers(), timeout=10)
    return _handle(r)


# ---- Stats ----
def get_stats():
    r = requests.get(f"{BASE_URL}/api/stats", timeout=10)
    return _handle(r)


def get_my_stats():
    r = requests.get(f"{BASE_URL}/api/my-stats", headers=_headers(), timeout=10)
    return _handle(r)
