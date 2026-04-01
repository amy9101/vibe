from django import forms
from .models import Notice


class NoticeForm(forms.ModelForm):
    class Meta:
        model = Notice
        fields = ('title', 'content', 'is_pinned')
        labels = {
            'title': '제목',
            'content': '내용',
            'is_pinned': '상단 고정',
        }
        widgets = {
            'content': forms.Textarea(attrs={'rows': 10}),
        }
