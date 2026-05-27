# 个人博客

基于 Streamlit + Flask 的轻量级个人博客系统，前后端分离架构，开箱即用。

## 功能

- **文章管理** — 发布、编辑、删除文章，支持 Markdown 格式
- **用户系统** — 注册、登录、Token 会话保持（7 天有效）
- **评论互动** — 登录用户可对文章发表评论
- **全文搜索** — 按关键词搜索文章标题和内容
- **分页浏览** — 首页文章列表，可自定义每页显示数量
- **个人统计** — 登录后查看自己文章的数量、浏览量和评论数
- **全站统计** — 未登录状态展示站点整体数据概览
- **响应式 UI** — 紫色主题，适配宽窄屏

## 技术栈

| 层级 | 技术 |
|------|------|
| 前端 UI | [Streamlit](https://streamlit.io) |
| 后端 API | [Flask](https://flask.palletsprojects.com) |
| 数据库 | SQLite |
| 认证 | UUID Token + Session 表 |
| HTTP 客户端 | requests |

## 项目结构

```
.
├── app.py                    # Streamlit 主入口（侧边栏、页面路由）
├── backend/
│   ├── app.py                # Flask 应用工厂
│   ├── auth.py               # Token 生成、验证、@require_auth 装饰器
│   ├── config.py             # 全局配置（密钥、端口、数据库路径）
│   ├── database.py           # SQLite 连接管理与建表
│   ├── models/
│   │   ├── user.py           # 用户数据访问
│   │   ├── post.py           # 文章数据访问
│   │   └── comment.py        # 评论数据访问
│   └── routes/
│       ├── auth_routes.py    # 注册/登录/登出 API
│       ├── post_routes.py    # 文章 CRUD + 统计 API
│       └── comment_routes.py # 评论 API
├── frontend/
│   ├── api_client.py         # 封装所有后端 API 调用
│   └── components.py         # 可复用 UI 组件（主题、卡片、统计栏等）
├── views/
│   ├── home.py               # 首页
│   ├── auth.py               # 登录 / 注册
│   ├── editor.py             # 发布 / 编辑文章
│   ├── my_posts.py           # 我的文章管理
│   └── post_detail.py        # 文章详情 + 评论
├── requirements.txt
└── blog.db                   # SQLite 数据库（启动时自动创建）
```

## 快速开始

### 环境要求

- Python 3.9+
- pip

### 安装

```bash
# 克隆仓库
git clone <your-repo-url>
cd 个人博客项目

# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 启动

```bash
streamlit run app.py
```

启动后：
- 前端界面：http://localhost:8501
- 后端 API：http://localhost:5050

Flask 后端作为守护线程随 Streamlit 自动启动，无需单独运行。

### 默认配置

配置文件位于 [backend/config.py](backend/config.py)：

| 配置项 | 默认值 | 说明 |
|--------|--------|------|
| `FLASK_PORT` | `5050` | Flask API 端口 |
| `SECRET_KEY` | 内置字符串 | Flask 密钥 |
| `TOKEN_EXPIRY_DAYS` | `7` | 登录有效期（天） |
| `DATABASE` | `blog.db` | SQLite 数据库文件路径 |

## API 概览

所有 API 以 `/api` 为前缀，返回统一 JSON 格式：

```json
{ "code": 200, "msg": "success", "data": { ... } }
```

### 认证

| 方法 | 路径 | 说明 | 认证 |
|------|------|------|------|
| POST | `/api/auth/register` | 注册 | 否 |
| POST | `/api/auth/login` | 登录 | 否 |
| POST | `/api/auth/logout` | 登出 | Bearer Token |
| GET | `/api/auth/me` | 获取当前用户信息 | Bearer Token |

### 文章

| 方法 | 路径 | 说明 | 认证 |
|------|------|------|------|
| GET | `/api/posts` | 文章列表（支持分页、搜索、作者过滤） | 否 |
| GET | `/api/posts/<id>` | 文章详情（含评论） | 否 |
| POST | `/api/posts` | 创建文章 | Bearer Token |
| PUT | `/api/posts/<id>` | 更新文章 | Bearer Token |
| DELETE | `/api/posts/<id>` | 删除文章 | Bearer Token |

### 评论

| 方法 | 路径 | 说明 | 认证 |
|------|------|------|------|
| POST | `/api/posts/<id>/comments` | 发表评论 | Bearer Token |

### 统计

| 方法 | 路径 | 说明 | 认证 |
|------|------|------|------|
| GET | `/api/stats` | 全站统计 | 否 |
| GET | `/api/my-stats` | 个人统计 | Bearer Token |

## 测试

### 手动测试

启动应用后，按以下流程验证核心功能：

1. **注册账号** — 点击侧边栏「登录 / 注册」，填写用户名、邮箱、密码完成注册，验证自动登录跳转
2. **发布文章** — 点击「写文章」，输入标题和正文，验证发布后跳转首页
3. **查看文章** — 在首页点击「阅读全文」，验证文章内容、作者、时间、阅读数显示正确
4. **发表评论** — 在文章详情页底部输入评论内容并提交
5. **编辑文章** — 在「我的文章」中点击「编辑」，修改内容后保存
6. **删除文章** — 在「我的文章」中点击「删除」，确认后验证文章消失
7. **搜索** — 在首页搜索框输入关键词，验证搜索结果
8. **分页** — 发布超过 10 篇文章后验证分页功能
9. **退出登录** — 点击侧边栏「退出登录」，验证回到未登录状态
10. **未登录拦截** — 未登录时点击「写文章」或「我的文章」，验证提示登录

### API 测试

后端为标准 Flask 应用，可使用任意 HTTP 测试工具：

```bash
# 使用 curl 测试注册
curl -X POST http://localhost:5050/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"test","email":"test@example.com","password":"123456"}'

# 测试登录
curl -X POST http://localhost:5050/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"test","password":"123456"}'

# 测试文章列表
curl http://localhost:5050/api/posts?page=1&per_page=5
```

### 未来自动化测试

建议添加以下测试层级：

- **后端单元测试** — 使用 `pytest` + `pytest-flask` 测试数据访问层和路由
- **API 集成测试** — 使用 `pytest` + Flask test client 测试完整请求-响应链路
- **前端测试** — 使用 Streamlit 的 `AppTest` 框架测试 UI 组件渲染和交互

## 常见问题

**Q: 启动后报连接错误？**
A: Flask 后端需要几秒钟启动。刷新页面试试，或检查端口 5050 是否被占用。

**Q: 如何重置数据库？**
A: 删除项目根目录下的 `blog.db` 文件，重启应用后会自动创建新库。

**Q: 如何修改端口？**
A: 编辑 [backend/config.py](backend/config.py) 中的 `FLASK_PORT`，以及 [frontend/api_client.py](frontend/api_client.py) 中的 `BASE_URL`。

## License

MIT
