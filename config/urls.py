from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

admin.site.site_header  = '회원관리'
admin.site.site_title   = '회원관리'
admin.site.index_title  = '관리 대시보드'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='home.html'), name='home'),

    # allauth: /login/ /signup/ /logout/ /password/change/ 등
    path('', include('allauth.account.urls')),

    # 커뮤니티 앱
    path('accounts/', include('accounts.urls')),   # /accounts/profile/
    path('notice/',   include('notice.urls')),
    path('board/',    include('board.urls')),
    path('schedule/', include('schedule.urls')),
    path('vote/',     include('vote.urls')),
    path('events/',   include('events.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
