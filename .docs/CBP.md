# CBP — Coding Best Practices
**프로젝트:** Vibe Community  
**버전:** 1.0.0

---

## 1. 개발 표준

### 1.1 Python / Django
```python
# ✅ 좋은 예: 명시적 필드 지정
Post.objects.filter(pk=pk).select_related('author').prefetch_related('likes')

# ❌ 나쁜 예: N+1 쿼리 유발
for post in Post.objects.all():
    print(post.author.nickname)  # 매번 쿼리 발생

# ✅ commit=False 패턴: 저장 전 추가 필드 설정
post = form.save(commit=False)
post.author = request.user
post.save()

# ✅ get_or_create: 중복 방지
like, created = Like.objects.get_or_create(post=post, user=request.user)

# ✅ get_object_or_404: 없으면 자동 404
post = get_object_or_404(Post, pk=pk, author=request.user)  # 권한 동시 검사
```

### 1.2 뷰 작성 순서
```python
# 모든 뷰는 아래 순서를 따른다
def my_view(request, pk):
    # 1. 권한 체크 (데코레이터 또는 수동)
    # 2. 객체 조회 (get_object_or_404)
    # 3. POST 처리 분기
    #    a. 폼 유효성 검사
    #    b. 비즈니스 로직
    #    c. 저장
    #    d. messages 설정
    #    e. redirect
    # 4. GET: 폼/데이터 준비
    # 5. render 반환
```

### 1.3 URL 네임스페이스
```python
# urls.py: app_name 반드시 설정
app_name = 'board'
urlpatterns = [path('<int:pk>/', views.post_detail, name='detail')]

# 템플릿에서 사용
{% url 'board:detail' post.pk %}

# 뷰에서 사용
return redirect('board:detail', pk=post.pk)
```

### 1.4 템플릿 태그 우선순위
```html
<!-- ✅ URL은 항상 url 태그 사용 -->
<a href="{% url 'board:list' %}">게시판</a>

<!-- ❌ 하드코딩 금지 -->
<a href="/board/">게시판</a>

<!-- ✅ CSRF는 모든 POST 폼에 필수 -->
<form method="post">
    {% csrf_token %}
</form>

<!-- ✅ 이미지/파일은 항상 if 체크 -->
{% if user.profile_image %}
    <img src="{{ user.profile_image.url }}">
{% endif %}
```

---

## 2. 보안 코딩 규칙

### 2.1 인증 및 권한
```python
# 로그인 필수: @login_required 데코레이터 사용
@login_required
def post_create(request): ...

# 관리자 전용: @staff_member_required 사용
@staff_member_required
def notice_create(request): ...

# 소유자 확인: get_object_or_404에 author 조건 포함
post = get_object_or_404(Post, pk=pk, author=request.user)
# → 남의 글을 수정/삭제하려 하면 404 반환 (403 대신 404로 존재 자체를 숨김)
```

### 2.2 파일 업로드
```python
# models.py: 경로와 필드 설정
profile_image = models.ImageField(upload_to='profiles/', blank=True, null=True)

# 반드시 Pillow가 설치되어 있어야 함 (이미지 검증)
# 업로드 크기 제한은 추후 settings.py에서 설정
# DATA_UPLOAD_MAX_MEMORY_SIZE = 5 * 1024 * 1024  # 5MB
```

### 2.3 AJAX 요청 보안
```javascript
// 모든 AJAX POST에 CSRF 토큰 포함 필수
fetch(url, {
    method: 'POST',
    headers: {
        'X-CSRFToken': '{{ csrf_token }}',
    }
})
```

---

## 3. 모델 설계 규칙

### 3.1 공통 필드
```python
# 생성일/수정일은 auto_now 사용
created_at = models.DateTimeField(auto_now_add=True)
updated_at = models.DateTimeField(auto_now=True)

# ForeignKey: settings.AUTH_USER_MODEL 참조 (User 직접 참조 금지)
author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

# related_name: 역참조 이름을 명시적으로 설정
comments = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
```

### 3.2 Meta 클래스
```python
class Post(models.Model):
    class Meta:
        verbose_name = '게시글'          # Admin 한글 표시
        verbose_name_plural = '게시글 목록'
        ordering = ['-created_at']       # 기본 정렬: 최신순
```

### 3.3 중복 방지
```python
# unique_together: 동일 조합 중복 방지
class Like(models.Model):
    class Meta:
        unique_together = ('post', 'user')  # 한 사람이 한 게시글에 좋아요 1번만
```

---

## 4. 폼(Form) 규칙

### 4.1 ModelForm 기본 구조
```python
class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('title', 'content', 'image')  # 명시적 필드 지정 (exclude 금지)
        labels = {'title': '제목', ...}          # 한글 레이블
        widgets = {'content': forms.Textarea(attrs={'rows': 10})}
```

### 4.2 폼에 포함하지 말 것
```python
# 이하 필드는 폼에 절대 포함하지 않음 (뷰에서 직접 설정)
# - author (request.user에서)
# - views, created_at, updated_at (자동)
# - is_staff, is_superuser (admin에서만)
```

---

## 5. 템플릿 규칙

### 5.1 상속 구조
```
base.html                     ← 모든 페이지의 부모
  ├── home.html
  ├── accounts/login.html
  ├── board/list.html
  └── ...

# 모든 템플릿은 반드시 base.html 상속
{% extends 'base.html' %}
{% block title %}페이지 제목{% endblock %}
{% block content %}내용{% endblock %}
```

### 5.2 블록 구조
```html
{% block title %}페이지명 - 커뮤니티{% endblock %}
{% block extra_head %}<!-- 페이지별 CSS/JS -->{% endblock %}
{% block content %}<!-- 메인 내용 -->{% endblock %}
{% block extra_js %}<!-- 페이지별 스크립트 -->{% endblock %}
```

### 5.3 XSS 방지
```html
<!-- Django 템플릿은 기본적으로 자동 이스케이프 -->
{{ user.nickname }}    ✅ 안전 (자동 이스케이프)
{{ content|safe }}     ❌ 사용자 입력에 절대 금지

<!-- 개행 유지가 필요한 경우 -->
<div class="whitespace-pre-wrap">{{ post.content }}</div>
```

---

## 6. 에러 처리 규칙

### 6.1 사용자 메시지
```python
# 모든 CUD 작업 후 messages 프레임워크 사용
messages.success(request, '게시글이 등록되었습니다.')
messages.warning(request, '이미 투표하셨습니다.')
messages.error(request, '처리 중 오류가 발생했습니다.')
```

### 6.2 404 처리
```python
# 존재하지 않는 리소스는 항상 get_object_or_404
# 직접 DoesNotExist 예외 처리 금지
post = get_object_or_404(Post, pk=pk)  # ✅
try:                                    # ❌ 불필요한 try/except
    post = Post.objects.get(pk=pk)
except Post.DoesNotExist:
    raise Http404
```

---

## 7. 커밋 메시지 규칙

```
feat: 새 기능 추가
fix: 버그 수정
style: 디자인/CSS 변경
refactor: 코드 구조 개선 (기능 변화 없음)
docs: 문서 수정
chore: 설정, 패키지 등 변경

예시:
feat: 게시글 좋아요 AJAX 기능 추가
fix: 대댓글 삭제 시 권한 체크 누락 수정
style: 투표 결과 프로그레스 바 색상 조정
```
