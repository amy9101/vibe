from django.db import models
from django.conf import settings


class Event(models.Model):
    title = models.CharField(max_length=200, verbose_name='일정 제목')
    description = models.TextField(blank=True, verbose_name='내용')
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='작성자')
    start_date = models.DateTimeField(verbose_name='시작일')
    end_date = models.DateTimeField(verbose_name='종료일')
    color = models.CharField(max_length=7, default='#3B82F6', verbose_name='색상')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = '일정'
        verbose_name_plural = '일정 목록'
        ordering = ['start_date']

    def __str__(self):
        return self.title
