# START — AI 세션 시작 가이드
> 새 대화를 시작할 때 이 파일을 먼저 읽는다.

---

## 프로젝트 한 줄 요약
Django 6 + Tailwind CSS + SQLite로 만드는 커뮤니티 웹사이트.  
비개발자와 Claude AI가 협업하는 "바이브 코딩" 방식으로 개발 중.

---

## 핵심 문서 읽기 순서
1. `START.md` (지금 이 파일) — 빠른 컨텍스트
2. `.docs/README.md` — 프로젝트 구조 전체 파악
3. `.docs/TCD.md` — 코딩 패턴과 철학
4. `.docs/DP.md` — UI/디자인 규칙
5. `.docs/CBP.md` — 코딩 표준

---

## 현재 기술 스택
```
Backend  : Django 6.0.3 (Python 3.14)
Auth     : django-allauth 65.15.0
Frontend : Tailwind CSS (CDN) + Alpine.js (CDN)
DB       : SQLite (db.sqlite3)
Icons    : Font Awesome 6.5
Calendar : FullCalendar.js 6.x
```

---

## 앱 구조 (한눈에)
```
accounts/  → 회원(User), 역할(USER/ADMIN), 프로필
notice/    → 공지사항 (관리자만 작성)
board/     → 자유게시판 (댓글, 대댓글, 좋아요, 이미지)
schedule/  → 캘린더 일정 (FullCalendar + JSON API)
vote/      → 투표/설문 (단일·복수 선택, 결과 그래프)
```

---

## 인증 URL 구조 (allauth)
```
/login/    → account_login    (allauth)
/signup/   → account_signup   (allauth)
/logout/   → account_logout   (allauth)
/accounts/profile/      → accounts:profile    (커스텀)
/accounts/profile/edit/ → accounts:profile_edit (커스텀)
/admin/                 → Django Admin
```

---

## User 모델 핵심 필드
```python
role     : Role.USER | Role.ADMIN  (TextChoices)
nickname : str  (blank 허용, 미입력 시 username 자동 설정)
is_staff : bool (True 이면 role도 ADMIN으로 자동 동기화)
is_admin_role : @property  (role==ADMIN or is_staff)
```

---

## 개발 규칙 (필수 암기)
- 모든 URL은 `{% url 'name' %}` 태그 사용, 하드코딩 금지
- 로그인/로그아웃 URL: `account_login`, `account_logout`, `account_signup`
- 프로필 URL: `accounts:profile`, `accounts:profile_edit`
- 모든 POST 폼에 `{% csrf_token %}` 필수
- 파일 업로드 폼: `enctype="multipart/form-data"` 필수
- 이미지 표시 전 반드시 `{% if obj.image %}` 체크
- 관리자 전용 뷰: `@staff_member_required` 데코레이터

---

## 색상 규칙
```
공지사항  → indigo
게시판   → purple
일정     → green
투표     → orange
삭제/경고 → red
```

---

## 서버 실행 방법
```bash
cd D:/Test/vibe_community
venv\Scripts\python.exe manage.py runserver
```
접속: http://127.0.0.1:8000  
관리자: http://127.0.0.1:8000/admin

---

## 현재 미구현 기능 (우선순위순)
1. 게시판 페이지네이션
2. 게시판/공지 검색
3. 이미지 업로드 크기 제한
4. 투표 마감일 자동 비활성화
5. 모바일 햄버거 메뉴
6. 비밀번호 변경 페이지 (allauth 제공, 템플릿만 추가)
