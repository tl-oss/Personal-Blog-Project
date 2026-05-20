import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_project.settings')
django.setup()

from django.contrib.auth.models import User
from blog.models import Article, Tag, SiteSettings
from faker import Faker
import random

fake = Faker('zh_CN')

def create_site_settings():
    if not SiteSettings.objects.exists():
        SiteSettings.objects.create(
            site_name='个人博客',
            site_description='分享技术、生活与思考的个人博客',
            site_keywords='博客,技术,Python,Django',
            about_page_content='''# 关于我

欢迎来到我的个人博客！

我是一名热爱技术的开发者，专注于 Python、Web 开发和人工智能领域。

## 联系方式

- Email: example@email.com
- GitHub: github.com/username

## 关于本站

本站使用 Django + Bootstrap 构建，主要分享技术文章、学习笔记和生活感悟。
''',
            github_url='https://github.com/',
            email='example@email.com',
        )
    print('网站设置已创建')

def create_tags():
    tags_data = [
        ('Python', 'python'),
        ('Django', 'django'),
        ('JavaScript', 'javascript'),
        ('前端', 'frontend'),
        ('后端', 'backend'),
        ('数据库', 'database'),
        ('算法', 'algorithm'),
        ('人工智能', 'ai'),
        ('机器学习', 'machine-learning'),
        ('生活随笔', 'life'),
    ]
    for name, slug in tags_data:
        Tag.objects.get_or_create(name=name, slug=slug)
    print('标签已创建')

def create_sample_user():
    if not User.objects.filter(username='admin').exists():
        user = User.objects.create_user(
            username='admin',
            email='admin@example.com',
            password='admin123456'
        )
        user.is_staff = True
        user.is_superuser = True
        user.save()
        print('示例用户已创建: admin / admin123456')

def create_sample_articles():
    if Article.objects.exists():
        print('已有文章，跳过创建')
        return

    user = User.objects.get(username='admin')
    tags = list(Tag.objects.all())

    sample_articles = [
        {
            'title': 'Django 4.2 新特性详解',
            'slug': 'django-42-features',
            'summary': '深入探讨 Django 4.2 版本带来的新特性和改进，包括数据库优化、异步处理等。',
            'content': '''# Django 4.2 新特性详解

Django 4.2 是一个重要的版本更新，带来了许多令人兴奋的新特性。

## 1. 数据库优化

新版本对数据库查询进行了重大优化，特别是在复杂查询场景下性能提升明显。

```python
# 示例代码
from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
```

## 2. 异步处理增强

Django 4.2 进一步完善了对异步视图和中间件的支持。

## 3. 其他改进

- 表单验证优化
- Admin 界面增强
- 安全特性提升

总体来说，Django 4.2 是一个值得升级的版本。
''',
        },
        {
            'title': 'Python 装饰器完全指南',
            'slug': 'python-decorators-guide',
            'summary': '从基础到高级，全面掌握 Python 装饰器的使用方法和应用场景。',
            'content': '''# Python 装饰器完全指南

装饰器是 Python 中非常重要的特性，掌握它能让你的代码更加优雅。

## 基础概念

装饰器本质上是一个接受函数作为参数的高阶函数。

```python
def simple_decorator(func):
    def wrapper():
        print("Before function call")
        func()
        print("After function call")
    return wrapper

@simple_decorator
def say_hello():
    print("Hello!")
```

## 带参数的装饰器

装饰器也可以接受参数，这需要多一层包装。

## 类装饰器

除了函数装饰器，Python 还支持类装饰器。

希望这篇文章能帮助你更好地理解和使用 Python 装饰器！
''',
        },
        {
            'title': 'Bootstrap 5 实战技巧',
            'slug': 'bootstrap5-tips',
            'summary': '分享一些 Bootstrap 5 的实用技巧，帮助你更快更好地构建响应式网页。',
            'content': '''# Bootstrap 5 实战技巧

Bootstrap 5 是目前最流行的前端框架之一。

## 1. 使用 CSS 变量

Bootstrap 5 大量使用 CSS 变量，方便自定义主题。

```css
:root {
    --bs-primary: #667eea;
}
```

## 2. 响应式工具类

灵活使用响应式工具类可以大大减少自定义 CSS。

## 3. 组件定制

Bootstrap 5 的组件都支持通过 Sass 变量进行深度定制。

掌握这些技巧，让你的 Bootstrap 开发效率翻倍！
''',
        },
        {
            'title': 'Markdown 写作最佳实践',
            'slug': 'markdown-best-practices',
            'summary': '分享一些 Markdown 写作的技巧和最佳实践，让你的文档更加专业。',
            'content': '''# Markdown 写作最佳实践

Markdown 是一种轻量级标记语言，非常适合技术写作。

## 基本语法

### 标题

使用 `#` 表示标题，支持 1-6 级。

### 代码块

使用三个反引号包裹代码块：

```python
print("Hello, Markdown!")
```

### 列表

有序和无序列表都非常简单。

## 进阶技巧

1. 使用表格展示数据
2. 使用脚注提供补充信息
3. 使用任务列表跟踪进度

希望这些技巧能帮助你写出更好的 Markdown 文档！
''',
        },
        {
            'title': '如何高效学习编程',
            'slug': 'how-to-learn-programming',
            'summary': '分享一些学习编程的方法和心得，帮助你少走弯路，快速提升。',
            'content': '''# 如何高效学习编程

学习编程是一个长期的过程，好的方法能让你事半功倍。

## 1. 打好基础

不要急于求成，扎实掌握基础知识非常重要。

## 2. 多实践

编程是一门实践性很强的技能，多写代码才能真正掌握。

## 3. 阅读优秀代码

学习他人的优秀代码是提升编程能力的有效途径。

## 4. 参与开源项目

参与开源项目不仅能锻炼技术，还能积累人脉。

## 5. 持续学习

技术更新很快，保持学习的习惯非常重要。

希望这些建议对正在学习编程的你有所帮助！
''',
        },
    ]

    for article_data in sample_articles:
        article = Article.objects.create(
            **article_data,
            author=user,
            status='published',
        )
        article.tags.add(*random.sample(tags, k=random.randint(1, 3)))
        print(f'已创建文章: {article.title}')

if __name__ == '__main__':
    print('开始初始化数据...')
    create_site_settings()
    create_tags()
    create_sample_user()
    create_sample_articles()
    print('数据初始化完成！')
