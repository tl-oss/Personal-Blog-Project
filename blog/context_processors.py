from .models import SiteSettings, Tag


def site_settings(request):
    settings = SiteSettings.objects.first()
    if not settings:
        settings = SiteSettings()
    return {
        'site_settings': settings,
        'popular_tags': Tag.objects.all()[:10],
    }
