from django import forms
from allauth.account.forms import SignupForm
from .models import User


class CustomSignupForm(SignupForm):
    """allauth 회원가입 폼 확장 - nickname 필드 추가"""
    nickname = forms.CharField(
        max_length=50,
        label='닉네임',
        widget=forms.TextInput(attrs={'placeholder': '커뮤니티에서 사용할 닉네임'}),
    )

    def save(self, request):
        user = super().save(request)
        user.nickname = self.cleaned_data['nickname']
        user.save()
        return user


class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('nickname', 'email', 'profile_image', 'bio')
        labels = {
            'nickname': '닉네임',
            'email': '이메일',
            'profile_image': '프로필 이미지',
            'bio': '자기소개',
        }
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4, 'placeholder': '자기소개를 입력하세요'}),
        }
