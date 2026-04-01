from django.db import models
from django.conf import settings


class Poll(models.Model):
    title = models.CharField(max_length=200, verbose_name='투표 제목')
    description = models.TextField(blank=True, verbose_name='설명')
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='작성자')
    is_multiple = models.BooleanField(default=False, verbose_name='복수 선택 허용')
    end_date = models.DateTimeField(null=True, blank=True, verbose_name='마감일')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='작성일')
    is_active = models.BooleanField(default=True, verbose_name='활성 여부')

    class Meta:
        verbose_name = '투표'
        verbose_name_plural = '투표 목록'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def total_votes(self):
        return PollVote.objects.filter(option__poll=self).count()


class PollOption(models.Model):
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE, related_name='options', verbose_name='투표')
    text = models.CharField(max_length=200, verbose_name='선택지')
    order = models.PositiveSmallIntegerField(default=0, verbose_name='순서')

    class Meta:
        verbose_name = '투표 선택지'
        verbose_name_plural = '투표 선택지 목록'
        ordering = ['order']

    def __str__(self):
        return f'{self.poll.title} - {self.text}'

    def vote_count(self):
        return self.votes.count()


class PollVote(models.Model):
    option = models.ForeignKey(PollOption, on_delete=models.CASCADE, related_name='votes', verbose_name='선택지')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='투표자')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = '투표 기록'
        verbose_name_plural = '투표 기록 목록'
        unique_together = ('option', 'user')

    def __str__(self):
        return f'{self.user} → {self.option}'
