from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone
from markdownx.models import MarkdownxField
from markdownx.utils import markdownify


class Tag(models.Model):
    name = models.CharField('标签名', max_length=50, unique=True)
    slug = models.SlugField('别名', max_length=50, unique=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        verbose_name = '标签'
        verbose_name_plural = verbose_name
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('tag_detail', kwargs={'slug': self.slug})

    def article_count(self):
        return self.articles.filter(status='published').count()


class Article(models.Model):
    STATUS_CHOICES = (
        ('draft', '草稿'),
        ('published', '已发布'),
    )

    title = models.CharField('标题', max_length=200)
    slug = models.SlugField('别名', max_length=200, unique_for_date='publish_date')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='articles', verbose_name='作者')
    content = MarkdownxField('正文')
    summary = models.TextField('摘要', max_length=500, blank=True)
    cover_image = models.ImageField('封面图', upload_to='article_covers/%Y/%m/', blank=True, null=True)
    tags = models.ManyToManyField(Tag, related_name='articles', verbose_name='标签', blank=True)
    status = models.CharField('状态', max_length=10, choices=STATUS_CHOICES, default='draft')
    views = models.PositiveIntegerField('浏览量', default=0)
    publish_date = models.DateTimeField('发布时间', default=timezone.now)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '文章'
        verbose_name_plural = verbose_name
        ordering = ['-publish_date', '-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('article_detail', kwargs={
            'year': self.publish_date.year,
            'month': self.publish_date.month,
            'day': self.publish_date.day,
            'slug': self.slug
        })

    def formatted_content(self):
        return markdownify(self.content)

    def increase_views(self):
        self.views += 1
        models.Model.save(self, update_fields=['views'])


class SiteSettings(models.Model):
    site_name = models.CharField('网站名称', max_length=100, default='个人博客')
    site_description = models.TextField('网站描述', max_length=500, blank=True)
    site_keywords = models.CharField('SEO关键词', max_length=200, blank=True)
    about_page_content = MarkdownxField('关于页面内容', blank=True)
    github_url = models.URLField('GitHub地址', blank=True)
    weibo_url = models.URLField('微博地址', blank=True)
    zhihu_url = models.URLField('知乎地址', blank=True)
    email = models.EmailField('联系邮箱', blank=True)
    icp_number = models.CharField('ICP备案号', max_length=50, blank=True)

    class Meta:
        verbose_name = '网站设置'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.site_name
