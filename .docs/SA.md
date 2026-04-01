# SA — System Architecture
**프로젝트:** Vibe Community  
**버전:** 1.0.0

---

## 1. 전체 시스템 구조

```
┌─────────────────────────────────────────────────────────┐
│                        Browser                          │
│   HTML + Tailwind CSS + Alpine.js + FullCalendar.js     │
└──────────────────────┬──────────────────────────────────┘
                       │ HTTP Request
                       ▼
┌─────────────────────────────────────────────────────────┐
│                   Django 6.0 (Python)                   │
│                                                         │
│  ┌─────────────┐   ┌──────────────────────────────────┐ │
│  │  Middleware  │   │           URL Router             │ │
│  │  - Security  │──▶│  /         → home               │ │
│  │  - Session   │   │  /accounts/→ accounts.urls      │ │
│  │  - CSRF      │   │  /notice/  → notice.urls        │ │
│  │  - Auth      │   │  /board/   → board.urls         │ │
│  │  - Messages  │   │  /schedule/→ schedule.urls      │ │
│  └─────────────┘   │  /vote/    → vote.urls          │ │
│                    │  /admin/   → django.admin        │ │
│                    └──────────────┬───────────────────┘ │
│                                   ▼                     │
│  ┌─────────────────────────────────────────────────────┐│
│  │                    Views Layer                       ││
│  │  accounts/ notice/ board/ schedule/ vote/           ││
│  │  views.py  views.py views.py views.py  views.py     ││
│  └──────────────────────┬──────────────────────────────┘│
│                         │                               │
│          ┌──────────────┼──────────────┐               │
│          ▼              ▼              ▼               │
│  ┌──────────────┐ ┌──────────┐ ┌───────────────┐       │
│  │  Models/ORM  │ │  Forms   │ │   Templates   │       │
│  │  (DB 조작)   │ │(유효성검사)│ │  (HTML 렌더링)│       │
│  └──────┬───────┘ └──────────┘ └───────────────┘       │
│         │                                               │
└─────────┼───────────────────────────────────────────────┘
          ▼
┌─────────────────────┐
│   SQLite Database   │
│    (db.sqlite3)     │
└─────────────────────┘
```

---

## 2. 앱 의존성 구조

```
config/               ← 프로젝트 설정 (다른 앱에 의존하지 않음)
    ├── settings.py
    └── urls.py ──────┬──── accounts
                      ├──── notice     ──→ accounts.User
                      ├──── board      ──→ accounts.User
                      ├──── schedule   ──→ accounts.User
                      └──── vote       ──→ accounts.User

의존 방향: 단방향 (accounts는 다른 앱을 참조하지 않음)
```

---

## 3. 요청-응답 데이터 플로우

### 3.1 일반 페이지 요청 (예: 게시글 목록)
```
GET /board/
    │
    ▼
board/urls.py → post_list 뷰
    │
    ▼
Post.objects.select_related('author').prefetch_related('likes', 'comments')
    │
    ▼
board/list.html 렌더링 (Tailwind CSS 스타일)
    │
    ▼
HTML Response → Browser
```

### 3.2 비동기 요청 (예: 좋아요)
```
POST /board/5/like/   (fetch API, CSRF 토큰 포함)
    │
    ▼
post_like 뷰
    │
    ▼
Like.objects.get_or_create(post=post, user=request.user)
    │
    ▼
JsonResponse({'liked': True, 'count': 3})
    │
    ▼
JavaScript → UI 즉시 업데이트 (페이지 새로고침 없음)
```

### 3.3 캘린더 이벤트 로딩
```
GET /schedule/events/   (FullCalendar가 자동 호출)
    │
    ▼
event_list_json 뷰
    │
    ▼
Event.objects.all() → ISO 8601 형식으로 직렬화
    │
    ▼
JsonResponse([{id, title, start, end, color, description}, ...])
    │
    ▼
FullCalendar.js → 캘린더에 렌더링
```

### 3.4 파일 업로드 플로우
```
POST /board/create/ (multipart/form-data)
    │
    ▼
PostForm(request.POST, request.FILES)
    │
    ▼
Pillow → 이미지 유효성 검사
    │
    ▼
MEDIA_ROOT/board/ 디렉토리에 저장
    │
    ▼
DB에 파일 경로(상대 경로)만 저장
    │
    ▼
/media/board/파일명 URL로 서빙
```

---

## 4. 인증 플로우

```
로그인 요청
    │
    ▼
Django AuthenticationMiddleware
    │
    ▼
세션 ID (쿠키) 검증 → request.user 설정
    │
    ├── 비로그인 → request.user = AnonymousUser
    └── 로그인됨 → request.user = User 객체

뷰에서 권한 체크:
    @login_required          → AnonymousUser면 /accounts/login/ 리다이렉트
    @staff_member_required   → is_staff=False면 /admin/login/ 리다이렉트
    get_object_or_404(Post, pk=pk, author=request.user)  → 타인 소유 → 404
```

---

## 5. 정적 파일 서빙 구조

```
개발 환경:
    /static/  → STATICFILES_DIRS = [BASE_DIR / 'static']
    /media/   → MEDIA_ROOT = BASE_DIR / 'media'
    (Django 개발 서버가 직접 서빙)

배포 환경 (미구현):
    python manage.py collectstatic
    → STATIC_ROOT = BASE_DIR / 'staticfiles'
    Nginx가 /static/, /media/ 직접 서빙
    Gunicorn은 Django 앱만 처리
```

---

## 6. 배포 아키텍처 (미래)

```
                    Internet
                       │
                    [Nginx]          ← SSL 종료, 정적 파일 서빙
                       │
              ┌────────┴────────┐
              │                 │
          [Gunicorn]       /static/, /media/
          (Django App)      직접 서빙
              │
          [SQLite]    →  [PostgreSQL] (트래픽 증가 시)
```

---

## 7. 기술 스택 버전 목록

| 기술 | 버전 | 용도 |
|------|------|------|
| Python | 3.14.3 | 런타임 |
| Django | 6.0.3 | 웹 프레임워크 |
| Pillow | 12.1.1 | 이미지 처리 |
| python-dotenv | 1.2.2 | 환경변수 관리 |
| Tailwind CSS | CDN (latest) | UI 스타일링 |
| Alpine.js | CDN 3.x | 프론트 인터랙션 |
| FullCalendar.js | 6.1.11 | 캘린더 UI |
| Font Awesome | 6.5.0 | 아이콘 |
| SQLite | 내장 | 데이터베이스 |
