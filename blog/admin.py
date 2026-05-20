from django.contrib import admin
from django.utils.html import format_html
from .models import Article, Tag, SiteSettings


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'article_count', 'created_at']
    search_fields = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

    def article_count(self, obj):
        return obj.article_count()
    article_count.short_description = '文章数'


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'status', 'views', 'publish_date', 'tag_list']
    list_filter = ['status', 'publish_date', 'author', 'tags']
    search_fields = ['title', 'content', 'summary']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'publish_date'
    raw_id_fields = ['author']
    readonly_fields = ['views', 'created_at', 'updated_at']
    fieldsets = (
        ('基本信息', {
            'fields': ('title', 'slug', 'author', 'status', 'cover_image')
        }),
        ('内容', {
            'fields': ('summary', 'content')
        }),
        ('分类', {
            'fields': ('tags',)
        }),
        ('发布信息', {
            'fields': ('publish_date', 'views', 'created_at', 'updated_at')
        }),
    )

    def tag_list(self, obj):
        return format_html(', '.join([tag.name for tag in obj.tags.all()]))
    tag_list.short_description = '标签'


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ['site_name', 'email']

    def has_add_permission(self, request):
        if SiteSettings.objects.exists():
            return False
        return True
