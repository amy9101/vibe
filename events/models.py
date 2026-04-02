from django.db import models
from django.conf import settings


class Event(models.Model):
    title = models.CharField(max_length=200, verbose_name='일정 제목')
    description = models.TextField(blank=True, verbose_name='설명')
    start_date = models.DateField(verbose_name='시작일')
    end_date = models.DateField(blank=True, null=True, verbose_name='종료일')
    location = models.CharField(max_length=200, blank=True, verbose_name='장소')
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='main_events',
        verbose_name='작성자',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = '일정'
        verbose_name_plural = '일정 목록'
        ordering = ['start_date']

    def __str__(self):
        return self.title

    def get_end_date_display(self):
        return self.end_date if self.end_date else self.start_date

    def google_calendar_url(self):
        start = self.start_date.strftime('%Y%m%d')
        end = self.get_end_date_display().strftime('%Y%m%d')
        # Google Calendar에서 end_date는 exclusive이므로 +1일 처리는 템플릿에서
        from urllib.parse import urlencode
        params = {
            'action': 'TEMPLATE',
            'text': self.title,
            'dates': f'{start}/{end}',
            'details': self.description,
            'location': self.location,
        }
        return 'https://calendar.google.com/calendar/render?' + urlencode(params)
