from django import forms
from .models import Article, Tag
from markdownx.widgets import MarkdownxWidget


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'slug', 'content', 'summary', 'cover_image', 'tags', 'status']
        widgets = {
            'content': MarkdownxWidget(),
            'tags': forms.CheckboxSelectMultiple(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['tags'].queryset = Tag.objects.all()
        self.fields['tags'].required = False
