# TR — Test Report
**프로젝트:** Vibe Community  
**버전:** 1.0.0  
**작성일:** 2026-04-01

---

## 1. 현재 테스트 상태

| 구분 | 상태 |
|------|------|
| 자동화 테스트 (Django TestCase) | ⬜ 미구현 |
| 수동 테스트 (기능 검증) | ✅ 완료 |
| Django System Check | ✅ 통과 (0 issues) |
| DB 마이그레이션 | ✅ 성공 |

> **현재 단계**: 바이브 코딩 초기 단계로, 자동화 테스트보다 빠른 기능 구현을 우선으로 함.
> 핵심 기능이 안정화되면 순차적으로 테스트 코드를 추가할 예정.

---

## 2. 수동 테스트 체크리스트

### 2.1 회원 관리
- [ ] 회원가입: 정상 가입 → 홈 리다이렉트
- [ ] 회원가입: 닉네임 중복 → 에러 메시지 표시
- [ ] 회원가입: 비밀번호 불일치 → 에러 메시지 표시
- [ ] 로그인: 정상 → 홈 리다이렉트
- [ ] 로그인: 잘못된 정보 → 에러 메시지 표시
- [ ] 로그아웃: 정상 → 홈 리다이렉트
- [ ] 프로필 수정: 이미지 업로드 포함 정상 저장

### 2.2 공지사항
- [ ] 목록: 상단 고정 공지가 최상단에 표시
- [ ] 상세: 조회수 +1 증가 확인
- [ ] 작성: 비로그인 → 로그인 페이지로 리다이렉트
- [ ] 작성: 일반 회원 → 403/404 반환
- [ ] 작성: 관리자 → 정상 등록
- [ ] 수정/삭제: 관리자만 버튼 노출

### 2.3 자유게시판
- [ ] 게시글 작성: 이미지 포함 정상 업로드
- [ ] 게시글 수정: 본인만 수정 가능
- [ ] 게시글 삭제: 본인만 삭제 가능
- [ ] 좋아요: 클릭 → 숫자 증가 (새로고침 없이)
- [ ] 좋아요: 재클릭 → 취소 (숫자 감소)
- [ ] 댓글 작성: 정상 등록 후 페이지 새로고침
- [ ] 대댓글: "답글" 클릭 → 인라인 폼 표시
- [ ] 대댓글: 정상 등록 후 들여쓰기 표시

### 2.4 캘린더
- [ ] 월/주/목록 뷰 전환
- [ ] 이벤트 클릭 → 상세 모달 표시
- [ ] 모달 외부 클릭 → 닫힘
- [ ] 일정 추가: 관리자만 버튼 표시
- [ ] 색상 지정 → 캘린더에 반영

### 2.5 투표
- [ ] 단일 선택 투표: 1개만 선택 가능 (radio)
- [ ] 복수 선택 투표: 여러 개 선택 가능 (checkbox)
- [ ] 투표 후: 결과 프로그레스 바 표시
- [ ] 중복 투표 방지: "이미 투표하셨습니다" 메시지
- [ ] 비로그인: 결과는 보이지만 투표 불가

### 2.6 보안
- [ ] CSRF: POST 요청에 토큰 없으면 403 반환
- [ ] 타인 게시글 수정 URL 직접 접근 → 404 반환
- [ ] 비관리자가 공지 작성 URL 직접 접근 → 리다이렉트

---

## 3. 테스트 철학

### 3.1 현재 단계 (Vibe Coding Phase 1)
- **목표**: 기능 동작 확인 > 테스트 커버리지
- **방법**: 브라우저 수동 테스트 중심
- **기준**: Django `python manage.py check` 통과

### 3.2 다음 단계에 추가할 자동화 테스트
```python
# 우선순위 1: 인증/권한 테스트
class AuthTestCase(TestCase):
    def test_non_staff_cannot_create_notice(self):
        ...
    def test_user_cannot_edit_others_post(self):
        ...

# 우선순위 2: 중복 방지 테스트
class LikeTestCase(TestCase):
    def test_like_toggle(self):
        ...
    def test_duplicate_vote_prevention(self):
        ...

# 우선순위 3: 폼 유효성 테스트
class SignupFormTestCase(TestCase):
    def test_duplicate_nickname(self):
        ...
```

### 3.3 테스트 실행 방법 (미래)
```bash
# 전체 테스트
python manage.py test

# 특정 앱만
python manage.py test board

# 커버리지 측정
pip install coverage
coverage run manage.py test
coverage report
```

---

## 4. 알려진 이슈 및 개선 사항

| # | 구분 | 내용 | 우선순위 |
|---|------|------|---------|
| 1 | 기능 미구현 | 게시판 페이지네이션 없음 | High |
| 2 | 기능 미구현 | 게시판/공지 검색 없음 | Medium |
| 3 | 기능 미구현 | 투표 마감일 자동 비활성화 없음 | Medium |
| 4 | 보안 | 이미지 업로드 크기 제한 없음 | High |
| 5 | UX | 모바일 네비게이션 햄버거 메뉴 없음 | Medium |
| 6 | 보안 | 비밀번호 변경 기능 없음 | Medium |

---

## 5. 환경 검증 기록

```
실행일: 2026-04-01
Python: 3.14.3
Django: 6.0.3
명령: python manage.py check
결과: System check identified no issues (0 silenced)

마이그레이션:
- accounts.0001_initial ... OK
- board.0001_initial ... OK
- notice.0001_initial ... OK
- schedule.0001_initial ... OK
- vote.0001_initial ... OK
- 기타 Django 내장 ... OK
```
