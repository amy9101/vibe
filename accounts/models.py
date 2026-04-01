from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    class Role(models.TextChoices):
        USER  = 'USER',  '일반 회원'
        ADMIN = 'ADMIN', '관리자'

    role = models.CharField(
        max_length=10,
        choices=Role.choices,
        default=Role.USER,
        verbose_name='역할',
    )
    nickname = models.CharField(
        max_length=50,
        blank=True,
        verbose_name='닉네임',
    )
    profile_image = models.ImageField(
        upload_to='profiles/',
        blank=True,
        null=True,
        verbose_name='프로필 이미지',
    )
    bio = models.TextField(blank=True, verbose_name='자기소개')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='가입일')

    class Meta:
        verbose_name = '회원'
        verbose_name_plural = '회원 목록'

    def __str__(self):
        return self.nickname or self.username

    def save(self, *args, **kwargs):
        # 닉네임 미설정 시 username 으로 자동 지정
        if not self.nickname:
            self.nickname = self.username
        # is_staff 이면 role 도 ADMIN 으로 동기화
        if self.is_staff:
            self.role = self.Role.ADMIN
        super().save(*args, **kwargs)

    @property
    def is_admin_role(self):
        return self.role == self.Role.ADMIN or self.is_staff
