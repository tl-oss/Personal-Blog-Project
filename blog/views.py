from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from django.urls import reverse_lazy
from django.db.models import Count
from django.utils import timezone
from .models import Article, Tag, SiteSettings
from .forms import ArticleForm


class ArticleListView(ListView):
    model = Article
    template_name = 'blog/article_list.html'
    context_object_name = 'articles'
    paginate_by = 8

    def get_queryset(self):
        return Article.objects.filter(status='published').select_related('author').prefetch_related('tags')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['recent_articles'] = Article.objects.filter(status='published')[:5]
        context['archives'] = Article.objects.filter(status='published').dates('publish_date', 'month', order='DESC')
        context['tags'] = Tag.objects.annotate(article_count=Count('articles')).filter(article_count__gt=0)
        return context


class ArticleDetailView(DetailView):
    model = Article
    template_name = 'blog/article_detail.html'
    context_object_name = 'article'

    def get_object(self):
        article = super().get_object()
        article.increase_views()
        return article

    def get_queryset(self):
        return Article.objects.filter(status='published').select_related('author').prefetch_related('tags')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        current_article = self.object
        context['previous_article'] = Article.objects.filter(
            status='published',
            publish_date__lt=current_article.publish_date
        ).order_by('-publish_date').first()
        context['next_article'] = Article.objects.filter(
            status='published',
            publish_date__gt=current_article.publish_date
        ).order_by('publish_date').first()
        return context


class ArticleCreateView(LoginRequiredMixin, CreateView):
    model = Article
    form_class = ArticleForm
    template_name = 'blog/article_form.html'
    success_url = reverse_lazy('article_list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        status = self.request.POST.get('status')
        if status:
            form.instance.status = status
        if form.instance.status == 'published':
            form.instance.publish_date = timezone.now()
        messages.success(self.request, '文章创建成功！')
        return super().form_valid(form)


class ArticleUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Article
    form_class = ArticleForm
    template_name = 'blog/article_form.html'
    success_url = reverse_lazy('article_list')

    def form_valid(self, form):
        status = self.request.POST.get('status')
        if status:
            form.instance.status = status
        if form.instance.status == 'published' and not self.object.publish_date:
            form.instance.publish_date = timezone.now()
        messages.success(self.request, '文章更新成功！')
        return super().form_valid(form)

    def test_func(self):
        article = self.get_object()
        return self.request.user == article.author


class ArticleDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Article
    template_name = 'blog/article_confirm_delete.html'
    success_url = reverse_lazy('article_list')

    def test_func(self):
        article = self.get_object()
        return self.request.user == article.author

    def delete(self, request, *args, **kwargs):
        messages.success(request, '文章已删除！')
        return super().delete(request, *args, **kwargs)


class TagListView(ListView):
    model = Tag
    template_name = 'blog/tag_list.html'
    context_object_name = 'tags'

    def get_queryset(self):
        return Tag.objects.annotate(article_count=Count('articles')).filter(article_count__gt=0)


class TagDetailView(DetailView):
    model = Tag
    template_name = 'blog/tag_detail.html'
    context_object_name = 'tag'
    slug_field = 'slug'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        tag = self.object
        context['articles'] = tag.articles.filter(status='published').select_related('author').prefetch_related('tags')
        return context


def archive_view(request, year, month):
    articles = Article.objects.filter(
        status='published',
        publish_date__year=year,
        publish_date__month=month
    ).select_related('author').prefetch_related('tags')
    context = {
        'articles': articles,
        'archive_date': f'{year}年{month}月',
        'recent_articles': Article.objects.filter(status='published')[:5],
        'archives': Article.objects.filter(status='published').dates('publish_date', 'month', order='DESC'),
        'tags': Tag.objects.annotate(article_count=Count('articles')).filter(article_count__gt=0),
    }
    return render(request, 'blog/archive.html', context)


def about_view(request):
    settings = SiteSettings.objects.first()
    context = {
        'settings': settings,
    }
    return render(request, 'blog/about.html', context)


def my_articles_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
    articles = Article.objects.filter(author=request.user).order_by('-created_at')
    context = {
        'articles': articles,
    }
    return render(request, 'blog/my_articles.html', context)
