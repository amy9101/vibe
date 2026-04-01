from django.urls import path
from . import views

app_name = 'vote'

urlpatterns = [
    path('', views.poll_list, name='list'),
    path('<int:pk>/', views.poll_detail, name='detail'),
    path('create/', views.poll_create, name='create'),
    path('<int:pk>/vote/', views.poll_vote, name='vote'),
    path('<int:pk>/delete/', views.poll_delete, name='delete'),
]
