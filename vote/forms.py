from django import forms
from django.forms import inlineformset_factory
from .models import Poll, PollOption


class PollForm(forms.ModelForm):
    class Meta:
        model = Poll
        fields = ('title', 'description', 'is_multiple', 'end_date')
        labels = {
            'title': '투표 제목',
            'description': '설명',
            'is_multiple': '복수 선택 허용',
            'end_date': '마감일',
        }
        widgets = {
            'end_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }


PollOptionFormSet = inlineformset_factory(
    Poll, PollOption,
    fields=('text',),
    labels={'text': '선택지'},
    extra=4,
    min_num=2,
    validate_min=True,
    can_delete=False,
)
