# DD — Database Design
**프로젝트:** Vibe Community  
**버전:** 1.0.0

---

## 1. 데이터베이스 개요

| 항목 | 내용 |
|------|------|
| 엔진 | SQLite (개발) → PostgreSQL (배포 확장 가능) |
| ORM | Django ORM (SQLAlchemy 미사용) |
| 파일 위치 | `db.sqlite3` (프로젝트 루트) |
| 마이그레이션 | Django Migrations |

---

## 2. ERD (Entity Relationship Diagram)

```
┌─────────────────────┐
│        User          │ ← accounts_user
│─────────────────────│
│ id (PK)             │
│ username (unique)   │
│ nickname (unique)   │
│ email               │
│ password            │
│ profile_image       │
│ bio                 │
│ is_staff            │
│ is_active           │
│ created_at          │
└──────────┬──────────┘
           │ 1
    ┌──────┼──────────────────────────────────────────┐
    │      │                                          │
    │ N    │ N                              N         │ N
    ▼      ▼                              ▼          ▼
┌──────┐ ┌────────┐              ┌──────────┐ ┌────────┐
│Notice│ │  Post  │              │  Event   │ │  Poll  │
└──┬───┘ └───┬────┘              └──────────┘ └───┬────┘
   │         │                                    │
   │         ├──── Comment (parent=null: 댓글)    │ 1
   │         │         └── Comment (parent!=null: 대댓글)
   │         │                                    ▼
   │         └──── Like                    ┌────────────┐
   │                                       │ PollOption │
   │                                       └─────┬──────┘
   │                                             │ 1
   │                                             ▼
   │                                       ┌──────────┐
   │                                       │ PollVote │
   └──── (관리자만 작성)                    └──────────┘
```

---

## 3. 테이블 상세 스키마

### 3.1 accounts_user (회원)
```sql
CREATE TABLE accounts_user (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    password        VARCHAR(128)  NOT NULL,
    last_login      DATETIME,
    is_superuser    BOOLEAN       NOT NULL DEFAULT 0,
    username        VARCHAR(150)  NOT NULL UNIQUE,
    first_name      VARCHAR(150)  NOT NULL DEFAULT '',
    last_name       VARCHAR(150)  NOT NULL DEFAULT '',
    email           VARCHAR(254)  NOT NULL DEFAULT '',
    is_staff        BOOLEAN       NOT NULL DEFAULT 0,
    is_active       BOOLEAN       NOT NULL DEFAULT 1,
    date_joined     DATETIME      NOT NULL,
    -- 커스텀 필드
    nickname        VARCHAR(50)   NOT NULL UNIQUE,
    profile_image   VARCHAR(100),           -- 파일 경로
    bio             TEXT          NOT NULL DEFAULT '',
    created_at      DATETIME      NOT NULL
);
```

| 필드 | 타입 | 제약 | 설명 |
|------|------|------|------|
| id | INTEGER | PK, AUTO | 기본 키 |
| username | VARCHAR(150) | UNIQUE | 로그인 아이디 |
| nickname | VARCHAR(50) | UNIQUE | 표시 이름 |
| email | VARCHAR(254) | - | 이메일 |
| password | VARCHAR(128) | - | PBKDF2 해시 |
| profile_image | VARCHAR(100) | NULL | 이미지 경로 |
| bio | TEXT | DEFAULT '' | 자기소개 |
| is_staff | BOOLEAN | DEFAULT 0 | 관리자 여부 |
| created_at | DATETIME | AUTO | 가입일 |

---

### 3.2 notice_notice (공지사항)
```sql
CREATE TABLE notice_notice (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    title       VARCHAR(200)  NOT NULL,
    content     TEXT          NOT NULL,
    author_id   INTEGER       NOT NULL REFERENCES accounts_user(id) ON DELETE CASCADE,
    is_pinned   BOOLEAN       NOT NULL DEFAULT 0,
    views       INTEGER       NOT NULL DEFAULT 0,
    created_at  DATETIME      NOT NULL,
    updated_at  DATETIME      NOT NULL
);
-- 인덱스
CREATE INDEX notice_notice_author_id ON notice_notice(author_id);
-- 기본 정렬: is_pinned DESC, created_at DESC
```

---

### 3.3 board_post (게시글)
```sql
CREATE TABLE board_post (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    title       VARCHAR(200)  NOT NULL,
    content     TEXT          NOT NULL,
    author_id   INTEGER       NOT NULL REFERENCES accounts_user(id) ON DELETE CASCADE,
    image       VARCHAR(100),
    views       INTEGER       NOT NULL DEFAULT 0,
    created_at  DATETIME      NOT NULL,
    updated_at  DATETIME      NOT NULL
);
CREATE INDEX board_post_author_id ON board_post(author_id);
```

---

### 3.4 board_like (좋아요)
```sql
CREATE TABLE board_like (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    post_id     INTEGER   NOT NULL REFERENCES board_post(id) ON DELETE CASCADE,
    user_id     INTEGER   NOT NULL REFERENCES accounts_user(id) ON DELETE CASCADE,
    created_at  DATETIME  NOT NULL,
    UNIQUE(post_id, user_id)    -- 중복 좋아요 방지
);
```

---

### 3.5 board_comment (댓글/대댓글)
```sql
CREATE TABLE board_comment (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    post_id     INTEGER   NOT NULL REFERENCES board_post(id) ON DELETE CASCADE,
    author_id   INTEGER   NOT NULL REFERENCES accounts_user(id) ON DELETE CASCADE,
    parent_id   INTEGER   REFERENCES board_comment(id) ON DELETE CASCADE,  -- NULL: 댓글, NOT NULL: 대댓글
    content     TEXT      NOT NULL,
    created_at  DATETIME  NOT NULL,
    updated_at  DATETIME  NOT NULL
);
CREATE INDEX board_comment_post_id   ON board_comment(post_id);
CREATE INDEX board_comment_parent_id ON board_comment(parent_id);
```

**자기 참조(Self-Referential) 관계:**
```
parent_id = NULL    → 최상위 댓글
parent_id = 댓글ID → 해당 댓글의 대댓글 (1단계만 지원)
```

---

### 3.6 schedule_event (일정)
```sql
CREATE TABLE schedule_event (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    title       VARCHAR(200)  NOT NULL,
    description TEXT          NOT NULL DEFAULT '',
    author_id   INTEGER       NOT NULL REFERENCES accounts_user(id) ON DELETE CASCADE,
    start_date  DATETIME      NOT NULL,
    end_date    DATETIME      NOT NULL,
    color       VARCHAR(7)    NOT NULL DEFAULT '#3B82F6',  -- HEX 색상코드
    created_at  DATETIME      NOT NULL
);
CREATE INDEX schedule_event_start_date ON schedule_event(start_date);
```

---

### 3.7 vote_poll (투표)
```sql
CREATE TABLE vote_poll (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    title       VARCHAR(200)  NOT NULL,
    description TEXT          NOT NULL DEFAULT '',
    author_id   INTEGER       NOT NULL REFERENCES accounts_user(id) ON DELETE CASCADE,
    is_multiple BOOLEAN       NOT NULL DEFAULT 0,   -- 복수선택 허용 여부
    end_date    DATETIME,                            -- NULL: 마감일 없음
    is_active   BOOLEAN       NOT NULL DEFAULT 1,
    created_at  DATETIME      NOT NULL
);
```

---

### 3.8 vote_polloption (투표 선택지)
```sql
CREATE TABLE vote_polloption (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    poll_id INTEGER       NOT NULL REFERENCES vote_poll(id) ON DELETE CASCADE,
    text    VARCHAR(200)  NOT NULL,
    order   SMALLINT      NOT NULL DEFAULT 0
);
CREATE INDEX vote_polloption_poll_id ON vote_polloption(poll_id);
```

---

### 3.9 vote_pollvote (투표 기록)
```sql
CREATE TABLE vote_pollvote (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    option_id   INTEGER   NOT NULL REFERENCES vote_polloption(id) ON DELETE CASCADE,
    user_id     INTEGER   NOT NULL REFERENCES accounts_user(id) ON DELETE CASCADE,
    created_at  DATETIME  NOT NULL,
    UNIQUE(option_id, user_id)    -- 같은 선택지에 중복 투표 방지
);
```

---

## 4. 관계 요약

| 관계 | 카디널리티 | 설명 |
|------|-----------|------|
| User → Post | 1:N | 한 유저가 여러 게시글 작성 |
| User → Comment | 1:N | 한 유저가 여러 댓글 작성 |
| User → Like | 1:N | 한 유저가 여러 게시글에 좋아요 |
| Post → Comment | 1:N | 한 게시글에 여러 댓글 |
| Comment → Comment | 1:N | 댓글에 대댓글 (자기참조) |
| Post → Like | 1:N | 한 게시글에 여러 좋아요 |
| User → Notice | 1:N | 관리자가 여러 공지 작성 |
| User → Event | 1:N | 관리자가 여러 일정 등록 |
| User → Poll | 1:N | 관리자가 여러 투표 생성 |
| Poll → PollOption | 1:N | 한 투표에 여러 선택지 |
| PollOption → PollVote | 1:N | 한 선택지에 여러 투표 기록 |
| User → PollVote | 1:N | 한 유저가 여러 투표 참여 |

---

## 5. 중복 방지 제약 (Unique Together)

| 테이블 | 조합 | 의미 |
|--------|------|------|
| board_like | (post_id, user_id) | 같은 게시글에 좋아요 1번만 |
| vote_pollvote | (option_id, user_id) | 같은 선택지에 투표 1번만 |
| accounts_user | username | 아이디 중복 불가 |
| accounts_user | nickname | 닉네임 중복 불가 |

---

## 6. PostgreSQL 전환 방법

```python
# settings.py - 단 1줄 변경
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('DB_NAME'),
        'USER': os.getenv('DB_USER'),
        'PASSWORD': os.getenv('DB_PASSWORD'),
        'HOST': os.getenv('DB_HOST', 'localhost'),
        'PORT': os.getenv('DB_PORT', '5432'),
    }
}

# 추가 패키지 설치
pip install psycopg2-binary

# 데이터 이전
python manage.py dumpdata > backup.json    # SQLite에서 백업
python manage.py migrate                   # PostgreSQL에 스키마 생성
python manage.py loaddata backup.json      # 데이터 복원
```
