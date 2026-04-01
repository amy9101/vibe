# TCD — Technical Context Document
**프로젝트:** Vibe Community  
**버전:** 1.0.0

---

## 1. 코딩 철학

### 1.1 핵심 원칙
1. **배터리 포함(Batteries Included)**: Django 내장 기능을 최대한 활용. 직접 구현보다 검증된 프레임워크 기능을 선호
2. **명시적 > 암묵적**: 코드의 의도가 한눈에 보여야 함. 과도한 추상화 지양
3. **보안 기본값**: 기본 설정이 가장 안전한 상태여야 함
4. **AI 친화적 구조**: 파일 하나만 읽어도 해당 기능을 이해할 수 있는 구조. 맥락을 최소화

### 1.2 바이브 코딩 원칙
- 비개발자와 AI가 협업하는 방식이므로, **코드보다 의도가 중요**
- 한 번의 대화에서 하나의 기능을 완성
- 기능이 작동한 뒤에 리팩토링

---

## 2. 기술 스택 선정 이유

### 2.1 Django (백엔드)
```python
# 선정 이유
- Admin 대시보드 내장 → 별도 구현 불필요
- 인증 시스템 내장 → 세션, CSRF, 비밀번호 해싱 자동
- ORM → SQL 없이 DB 조작, SQLite→PostgreSQL 전환 용이
- 검증된 보안 → 인스타그램, Pinterest, NASA 사용
- AI 코드 생성 품질 최상위권
```

### 2.2 SQLite (데이터베이스)
```python
# 선정 이유
- 별도 DB 서버 불필요 → 즉시 시작 가능
- 파일 하나(db.sqlite3)로 관리
# 전환 조건: 동시 접속자 100명 초과 시 PostgreSQL 전환
# 전환 방법: settings.py DATABASES 설정 1줄 변경
```

### 2.3 Tailwind CSS (프론트엔드)
```html
<!-- 선정 이유 -->
<!-- CDN 방식으로 빌드 도구 불필요 -->
<!-- 유틸리티 클래스로 디자인 일관성 유지 -->
<!-- AI가 클래스 이름만으로 디자인 의도 파악 가능 -->
<script src="https://cdn.tailwindcss.com"></script>
```

### 2.4 Alpine.js (프론트엔드 인터랙션)
```html
<!-- 선정 이유 -->
<!-- React/Vue 없이 드롭다운, 모달, 토글 구현 -->
<!-- HTML 안에 로직이 있어 AI가 수정하기 쉬움 -->
<!-- 번들러 불필요, CDN으로 즉시 사용 -->
<div x-data="{ open: false }">
  <button @click="open = !open">메뉴</button>
  <div x-show="open">드롭다운</div>
</div>
```

---

## 3. 아키텍처 패턴

### 3.1 MVT (Model-View-Template)
Django의 기본 패턴. MVC와 유사하지만 View가 Controller 역할을 함.

```
요청(Request)
    ↓
URLs (urls.py)          # 어느 뷰로 보낼지 결정
    ↓
Views (views.py)        # 비즈니스 로직 처리
    ↓
Models (models.py)      # DB 조회/저장
    ↓
Templates (*.html)      # HTML 렌더링
    ↓
응답(Response)
```

### 3.2 앱 분리 전략
각 도메인을 독립적인 Django 앱으로 분리. 의존성 방향은 단방향.

```
accounts  ←  notice
          ←  board   (Post, Comment, Like 모두 accounts.User 참조)
          ←  schedule
          ←  vote
```

### 3.3 권한 계층
```python
# 3단계 권한 구조
비로그인   → 읽기만 가능 (공지, 게시글, 일정, 투표 결과)
로그인     → 게시글 작성, 댓글, 좋아요, 투표 참여
관리자(is_staff=True) → 공지/일정/투표 관리, Django Admin 접근
```

---

## 4. 코딩 패턴

### 4.1 뷰 작성 패턴 (함수 기반 뷰)
```python
# 표준 패턴: 권한 → 조회 → 처리 → 응답
@login_required                          # 1. 권한 체크
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():              # 2. 유효성 검사
            post = form.save(commit=False)
            post.author = request.user   # 3. 비즈니스 로직
            post.save()
            messages.success(request, '게시글이 등록되었습니다.')
            return redirect('board:detail', pk=post.pk)  # 4. 리다이렉트
    else:
        form = PostForm()
    return render(request, 'board/form.html', {'form': form})  # 5. 렌더링
```

### 4.2 조회수 업데이트 패턴
```python
# F() 표현식 대신 직접 업데이트 (단순성 우선)
Post.objects.filter(pk=pk).update(views=post.views + 1)
```

### 4.3 비동기 좋아요 패턴
```python
# 서버: JsonResponse 반환
def post_like(request, pk):
    like, created = Like.objects.get_or_create(post=post, user=request.user)
    if not created:
        like.delete()
    return JsonResponse({'liked': created, 'count': post.like_count()})

# 클라이언트: fetch API
fetch(`/board/${postId}/like/`, { method: 'POST', headers: {'X-CSRFToken': csrfToken} })
    .then(res => res.json())
    .then(data => { /* UI 업데이트 */ })
```

### 4.4 캘린더 JSON API 패턴
```python
# FullCalendar가 요구하는 형식으로 직렬화
def event_list_json(request):
    events = Event.objects.all()
    data = [{'id': e.pk, 'title': e.title, 'start': e.start_date.isoformat(), ...} for e in events]
    return JsonResponse(data, safe=False)
```

---

## 5. 보안 설정

### 5.1 적용된 보안
```python
# settings.py
SESSION_COOKIE_HTTPONLY = True   # JS에서 세션 쿠키 접근 불가
CSRF_COOKIE_HTTPONLY = True      # CSRF 토큰 JS 접근 제한
# Django 기본 제공
# - CSRF 미들웨어 (모든 POST 요청 검증)
# - XSS 방어 (템플릿 자동 이스케이프)
# - SQL Injection 방어 (ORM 파라미터 바인딩)
# - Clickjacking 방어 (X-Frame-Options 헤더)
# - 비밀번호 해싱 (PBKDF2 + SHA256)
```

### 5.2 배포 시 추가 필요
```python
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com']
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 31536000
```

---

## 6. 환경 설정 관리

```python
# .env 파일로 민감 정보 분리
SECRET_KEY=...   # 절대 코드에 하드코딩 금지
DEBUG=True       # 배포 시 반드시 False

# settings.py에서 읽기
from dotenv import load_dotenv
load_dotenv()
SECRET_KEY = os.getenv('SECRET_KEY', 'fallback-only-for-dev')
```

---

## 7. 파일 명명 규칙

| 구분 | 규칙 | 예시 |
|------|------|------|
| Python 파일 | snake_case | `post_create`, `notice_list` |
| 템플릿 파일 | snake_case | `board/detail.html` |
| URL name | snake_case, 앱명:동작 | `board:detail`, `notice:list` |
| 모델 클래스 | PascalCase | `Post`, `PollOption` |
| CSS 클래스 | Tailwind 유틸리티 | `bg-indigo-600 rounded-xl` |
| 미디어 업로드 경로 | 앱명/ | `profiles/`, `board/` |
