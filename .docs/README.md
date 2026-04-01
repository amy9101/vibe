# Vibe Community

> 바이브 코딩(AI-driven development) 방식으로 구축하는 커뮤니티 웹사이트

---

## 비전

**"코딩을 몰라도 만들 수 있는 커뮤니티 플랫폼"**

비개발자와 AI(Claude)가 대화하며 완성하는 프로젝트. 공지, 소통, 일정, 투표를 한 곳에서 관리하며, 구성원의 연결을 강화한다.

---

## 현재 상태 (2026-04-01)

| 구분 | 상태 |
|------|------|
| 백엔드 (모델, 뷰, URL) | ✅ 완료 |
| 프론트엔드 (모든 템플릿) | ✅ 완료 |
| DB 마이그레이션 | ✅ 완료 |
| 관리자 패널 | ✅ 완료 |
| 페이지네이션 | ⬜ 미구현 |
| 검색 기능 | ⬜ 미구현 |
| 비밀번호 변경 | ⬜ 미구현 |
| 실서버 배포 설정 | ⬜ 미구현 |

---

## 기술 스택

```
Backend    : Django 6.0.3 (Python 3.14)
Frontend   : Tailwind CSS (CDN) + Alpine.js (CDN)
Database   : SQLite → PostgreSQL 전환 가능
캘린더     : FullCalendar.js 6.x
이미지처리 : Pillow
환경설정   : python-dotenv
```

---

## 프로젝트 구조

```
vibe_community/
│
├── config/                 # Django 프로젝트 설정
│   ├── settings.py         # 환경 설정 (언어, DB, 보안 등)
│   ├── urls.py             # 루트 URL 라우팅
│   └── wsgi.py
│
├── accounts/               # 회원 관리
│   ├── models.py           # User (AbstractUser 확장)
│   ├── views.py            # 회원가입, 프로필
│   ├── forms.py            # SignupForm, ProfileEditForm
│   └── urls.py
│
├── notice/                 # 공지사항
│   ├── models.py           # Notice
│   ├── views.py            # CRUD (관리자 전용 쓰기)
│   └── ...
│
├── board/                  # 자유게시판
│   ├── models.py           # Post, Comment, Like
│   ├── views.py            # CRUD + 좋아요(AJAX) + 댓글
│   └── ...
│
├── schedule/               # 캘린더 일정
│   ├── models.py           # Event
│   ├── views.py            # CRUD + JSON API
│   └── ...
│
├── vote/                   # 투표
│   ├── models.py           # Poll, PollOption, PollVote
│   ├── views.py            # 투표 참여 + 결과
│   └── ...
│
├── templates/              # HTML 템플릿 (Tailwind CSS)
│   ├── base.html           # 공통 레이아웃 (네비, 푸터)
│   ├── home.html           # 메인 홈
│   ├── accounts/
│   ├── notice/
│   ├── board/
│   ├── schedule/
│   └── vote/
│
├── static/                 # CSS, JS, 이미지 (정적 파일)
├── media/                  # 업로드 파일 (프로필, 게시글 이미지)
├── .docs/                  # 프로젝트 문서
├── .env                    # 환경 변수 (비밀키, 디버그 설정)
├── db.sqlite3              # SQLite 데이터베이스
└── requirements.txt        # Python 패키지 목록
```

---

## 빠른 시작

```bash
# 1. 가상환경 활성화
cd D:/Test/vibe_community
venv/Scripts/activate          # Windows
# source venv/bin/activate     # Mac/Linux

# 2. 의존성 설치 (최초 1회)
pip install -r requirements.txt

# 3. DB 마이그레이션 (최초 1회)
python manage.py migrate

# 4. 관리자 계정 생성 (최초 1회)
python manage.py createsuperuser

# 5. 개발 서버 실행
python manage.py runserver
```

**접속 주소**
- 홈: http://127.0.0.1:8000
- 관리자: http://127.0.0.1:8000/admin

---

## URL 구조

| URL | 설명 |
|-----|------|
| `/` | 홈 |
| `/accounts/signup/` | 회원가입 |
| `/accounts/login/` | 로그인 |
| `/accounts/profile/` | 내 프로필 |
| `/notice/` | 공지사항 목록 |
| `/board/` | 자유게시판 목록 |
| `/schedule/` | 캘린더 |
| `/vote/` | 투표 목록 |
| `/admin/` | 관리자 대시보드 |

---

## 환경 변수 (.env)

```env
SECRET_KEY=your-secret-key-here          # Django 비밀 키
DEBUG=True                                # 개발: True, 배포: False
```

---

## 개발 원칙

1. **AI 리딩**: 모든 코드는 Claude가 작성하고 설명한다
2. **단계별 개발**: 한 번에 하나의 기능을 완성한다
3. **문서화**: 변경 사항은 `.docs/` 폴더에 반영한다
4. **보안 우선**: 검증된 Django 내장 기능을 최대한 활용한다
