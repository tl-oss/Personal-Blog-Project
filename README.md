# 个人博客系统

一个功能完整的个人博客系统，使用 Python + Django + Bootstrap 构建。

## 功能特性

- 用户注册和登录系统
- 文章创建、编辑、删除和发布
- 文章列表和详情页
- 支持 Markdown 格式的正文编辑和渲染
- 代码高亮显示
- 基于标签的文章分类
- 按月归档功能
- 响应式设计，支持移动端
- 美观的 UI 界面

## 技术栈

- **后端**: Python 3.9+, Django 4.2
- **前端**: Bootstrap 5, Font Awesome
- **Markdown**: django-markdownx, Pygments
- **表单**: django-crispy-forms, crispy-bootstrap5
- **数据库**: SQLite3 (默认)

## 项目结构

```
全栈博客系统/
├── blog_project/          # 项目配置目录
│   ├── __init__.py
│   ├── settings.py        # 项目设置
│   ├── urls.py            # 主路由配置
│   ├── asgi.py
│   └── wsgi.py
├── blog/                  # 博客应用
│   ├── migrations/        # 数据库迁移文件
│   ├── __init__.py
│   ├── admin.py           # 后台管理配置
│   ├── apps.py
│   ├── context_processors.py
│   ├── forms.py           # 表单定义
│   ├── models.py          # 数据模型
│   ├── urls.py            # 博客路由
│   └── views.py           # 视图函数
├── accounts/              # 用户认证应用
│   ├── migrations/
│   ├── __init__.py
│   ├── apps.py
│   ├── forms.py
│   ├── urls.py
│   └── views.py
├── templates/             # 模板目录
│   ├── base.html          # 基础模板
│   ├── blog/              # 博客模板
│   └── accounts/          # 用户认证模板
├── static/                # 静态文件目录
│   ├── css/
│   └── js/
├── media/                 # 媒体文件目录 (上传的图片等)
├── manage.py              # Django 管理脚本
├── requirements.txt       # 依赖包列表
└── init_data.py           # 初始化数据脚本
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 数据库迁移

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. 创建超级用户 (可选)

```bash
python manage.py createsuperuser
```

或者使用初始化脚本创建示例数据：

```bash
pip install faker
python init_data.py
```

初始化脚本会创建：
- 网站设置
- 示例标签
- 管理员用户 (admin / admin123456)
- 5 篇示例文章

### 4. 运行开发服务器

```bash
python manage.py runserver
```

访问 http://127.0.0.1:8000/ 查看博客。

### 5. 访问后台管理

访问 http://127.0.0.1:8000/admin/ 使用管理员账户登录。

## 使用说明

### 用户功能

- **注册**: 访问 `/accounts/register/` 注册新账户
- **登录**: 访问 `/accounts/login/` 登录
- **写文章**: 登录后点击右上角菜单的"写文章"
- **我的文章**: 查看和管理自己的所有文章

### 文章管理

- **创建文章**: 支持 Markdown 编辑，可添加封面图和标签
- **草稿/发布**: 文章可以保存为草稿或直接发布
- **编辑/删除**: 只有文章作者可以编辑或删除文章

### 标签和归档

- **标签**: 每篇文章可以添加多个标签，通过标签可以筛选相关文章
- **归档**: 文章按月归档，方便按时间浏览

### Markdown 支持

支持标准 Markdown 语法，包括：
- 标题、列表、链接、图片
- 代码块 (带语法高亮)
- 表格、引用
- 更多扩展语法

## 自定义配置

### 修改网站信息

登录后台管理 (`/admin/`)，在"网站设置"中可以修改：
- 网站名称
- 网站描述
- SEO 关键词
- 关于页面内容
- 社交媒体链接
- 联系邮箱

### 修改主题颜色

编辑 `static/css/style.css` 中的 CSS 变量：

```css
:root {
    --primary-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    --dark-gradient: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
}
```

## 生产部署

### 注意事项

1. 修改 `settings.py` 中的 `SECRET_KEY`
2. 设置 `DEBUG = False`
3. 配置 `ALLOWED_HOSTS`
4. 配置静态文件收集: `python manage.py collectstatic`
5. 使用生产级数据库 (推荐 PostgreSQL 或 MySQL)
6. 使用 Gunicorn 或 uWSGI 作为应用服务器
7. 使用 Nginx 作为反向代理

### 推荐部署方式

- Docker 容器化部署
- 使用 Nginx + Gunicorn + PostgreSQL
- 配置 HTTPS

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！
