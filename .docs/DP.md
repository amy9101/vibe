# DP — Design Principles
**프로젝트:** Vibe Community  
**버전:** 1.0.0

---

## 1. 디자인 철학

### 1.1 핵심 원칙
1. **명료성(Clarity)**: 사용자가 지금 어디 있고, 무엇을 할 수 있는지 한눈에 보여야 한다
2. **일관성(Consistency)**: 같은 행동은 같은 모양으로. 버튼, 카드, 간격이 통일되어야 한다
3. **친근함(Friendliness)**: 딱딱한 관공서 스타일이 아닌, 따뜻하고 현대적인 느낌
4. **반응성(Responsiveness)**: 모바일부터 데스크탑까지 자연스럽게 작동

---

## 2. 색상 시스템

### 2.1 브랜드 색상
```
Primary   : Indigo-600 (#4F46E5)  → 메인 CTA, 로고, 링크 활성 상태
Secondary : Purple-600 (#9333EA)  → 게시판 (보조 강조)
```

### 2.2 기능별 색상 코딩
| 기능 | 색상 | Tailwind 클래스 | 이유 |
|------|------|----------------|------|
| 공지사항 | Indigo | `text-indigo-600`, `bg-indigo-100` | 신뢰, 공식성 |
| 자유게시판 | Purple | `text-purple-600`, `bg-purple-100` | 창의, 소통 |
| 일정/캘린더 | Green | `text-green-600`, `bg-green-100` | 성장, 계획 |
| 투표 | Orange | `text-orange-500`, `bg-orange-100` | 활력, 참여 |
| 삭제/경고 | Red | `text-red-500`, `bg-red-50` | 위험, 주의 |
| 성공 | Green | `text-green-800`, `bg-green-50` | 완료 |

### 2.3 중립 색상
```
배경       : gray-50   (#F9FAFB)  → 페이지 전체 배경
카드       : white     (#FFFFFF)  → 콘텐츠 카드
테두리     : gray-100  (#F3F4F6)  → 카드 테두리
텍스트     : gray-900  (#111827)  → 제목
부제목     : gray-600  (#4B5563)  → 본문
힌트       : gray-400  (#9CA3AF)  → 날짜, 메타 정보
```

---

## 3. 타이포그래피

### 3.1 폰트
- 시스템 폰트 스택 (Tailwind 기본값)
- 한국어는 OS 기본 폰트 (맑은 고딕/Apple SD Gothic Neo) 사용

### 3.2 텍스트 위계
| 용도 | 클래스 | 크기 |
|------|--------|------|
| 페이지 제목 | `text-2xl font-bold text-gray-900` | 24px Bold |
| 섹션 제목 | `text-xl font-bold text-gray-900` | 20px Bold |
| 카드 제목 | `text-lg font-semibold text-gray-800` | 18px SemiBold |
| 본문 | `text-sm text-gray-700` | 14px Regular |
| 메타 정보 | `text-xs text-gray-400` | 12px Regular |

---

## 4. 컴포넌트 패턴

### 4.1 카드 (Card)
```html
<!-- 기본 카드 패턴 -->
<div class="bg-white rounded-2xl shadow-sm border border-gray-100 p-6">
  <!-- 내용 -->
</div>

<!-- 호버 효과가 있는 링크 카드 -->
<a class="bg-white rounded-2xl shadow-sm border border-gray-100 p-6
          hover:shadow-md hover:border-indigo-200 transition">
```

### 4.2 버튼 (Button)
```html
<!-- Primary: 주요 행동 (1개/화면) -->
<button class="px-4 py-2 bg-indigo-600 text-white text-sm font-medium rounded-xl hover:bg-indigo-700 transition">

<!-- Secondary: 보조 행동 -->
<button class="px-4 py-2 border border-gray-200 text-sm text-gray-600 rounded-xl hover:bg-gray-50 transition">

<!-- Danger: 삭제 -->
<button class="px-4 py-2 border border-red-200 text-sm text-red-500 rounded-xl hover:bg-red-50 transition">

<!-- Full-width: 폼 제출 -->
<button class="w-full py-3 bg-indigo-600 text-white font-semibold rounded-xl hover:bg-indigo-700 transition">
```

### 4.3 입력 필드 (Input)
```html
<!-- 기본 텍스트 입력 -->
<input class="w-full px-4 py-2.5 border border-gray-200 rounded-xl
              focus:outline-none focus:ring-2 focus:ring-indigo-300 focus:border-indigo-400
              transition text-sm">

<!-- 에러 상태 -->
<input class="... border-red-300 focus:ring-red-300">
```

### 4.4 배지 (Badge)
```html
<!-- 상단 고정 공지 -->
<span class="px-2 py-0.5 bg-red-100 text-red-600 text-xs font-bold rounded-md">공지</span>

<!-- 복수선택 투표 -->
<span class="px-2 py-0.5 bg-blue-100 text-blue-600 text-xs font-medium rounded-md">복수선택</span>
```

### 4.5 알림 메시지 (Toast)
```html
<!-- Alpine.js로 자동 닫기 가능 -->
<!-- 성공: green, 경고: yellow, 오류: red, 정보: blue -->
<div x-data="{ show: true }" x-show="show"
     class="bg-green-50 text-green-800 border border-green-200 rounded-lg p-4">
```

---

## 5. 레이아웃 규칙

### 5.1 컨테이너
```html
<!-- 모든 페이지의 최대 너비: 6xl (1152px) -->
<main class="max-w-6xl mx-auto px-4 py-8 w-full">

<!-- 좁은 폼 페이지: max-w-md (448px) 또는 max-w-lg (512px) -->
<!-- 일반 콘텐츠: max-w-3xl (768px) -->
<!-- 캘린더 등 넓은 페이지: max-w-5xl (1024px) -->
```

### 5.2 간격 체계
```
섹션 간격     : mb-6, mb-8, py-8
카드 내부 패딩 : p-6, p-8
목록 아이템   : px-6 py-4
폼 필드 간격  : space-y-4, space-y-5
버튼 그룹     : flex gap-3
```

### 5.3 반응형 그리드
```html
<!-- 홈 바로가기 카드: 모바일 2열, 데스크탑 4열 -->
<div class="grid grid-cols-2 md:grid-cols-4 gap-4">

<!-- 네비게이션: 모바일 숨김, 데스크탑 표시 -->
<div class="hidden md:flex">
```

---

## 6. 아이콘 규칙

Font Awesome 6.5 사용. 기능별 아이콘 고정:

| 기능 | 아이콘 | 클래스 |
|------|--------|--------|
| 공지사항 | 확성기 | `fa-bullhorn` |
| 게시판 | 말풍선 | `fa-comments` |
| 일정 | 캘린더 | `fa-calendar-days` |
| 투표 | 설문 | `fa-square-poll-vertical` |
| 사용자 | 사람 | `fa-user` |
| 수정 | 펜 | `fa-pen` |
| 삭제 | 휴지통 | `fa-trash` |
| 좋아요 | 하트 | `fa-heart` |
| 댓글 | 말풍선 | `fa-comment` |
| 뒤로가기 | 왼쪽 화살표 | `fa-chevron-left` |

---

## 7. UI 제약사항

1. **이모지 사용 금지**: 모든 아이콘은 Font Awesome으로 통일
2. **인라인 스타일 금지**: 반드시 Tailwind 클래스 사용
3. **테두리 반경**: `rounded-xl` (12px) 또는 `rounded-2xl` (16px)만 사용. `rounded-md`는 배지에만
4. **그림자**: `shadow-sm` 기본, 호버 시 `shadow-md`
5. **색상 직접 지정 금지**: Tailwind 팔레트 색상만 사용 (캘린더 이벤트 색상 제외)
6. **애니메이션**: `transition` 클래스만 사용. 복잡한 애니메이션 지양
