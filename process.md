# Smart Budget Tracker — 개발 과정

## 프로젝트 개요
Django 6.0 + SQLite 기반 개인 지출 관리 웹 애플리케이션.  
카테고리별 수입/지출 기록, 월별 통계, 파이차트 시각화 기능 제공.

---

## 기술 스택

| 항목 | 기술 |
|------|------|
| Backend | Python 3.12 + Django 6.0.4 |
| Database | SQLite3 (Django ORM) |
| Frontend | Bootstrap 5.3 (Dark Theme) + Chart.js 4.4 |
| 패키지관리 | uv (Python package manager) |
| 버전관리 | Git + GitHub |

---

## 시스템 구조 (Mermaid)

```mermaid
flowchart TD
    U[사용자 브라우저] -->|HTTP Request| DJ[Django dev server\n0.0.0.0:8000]
    DJ --> URL[urls.py\nURL 라우터]
    URL --> V[views.py\n비즈니스 로직]
    V --> ORM[Django ORM]
    ORM --> DB[(SQLite3\ndb.sqlite3)]
    DB --> ORM
    ORM --> V
    V --> T[Templates\nHTML + Bootstrap]
    T -->|HTTP Response| U

    subgraph Models
        CA[Category\n카테고리 모델]
        TR[Transaction\n거래 모델]
        CA -->|FK| TR
    end

    ORM --- Models
```

---

## 데이터 모델

```mermaid
erDiagram
    Category {
        int id PK
        string name
        string category_type
        string icon
        string color
    }
    Transaction {
        int id PK
        string title
        decimal amount
        string transaction_type
        int category_id FK
        date date
        string note
        datetime created_at
    }
    Category ||--o{ Transaction : "has"
```

---

## 주요 기능 구현

### 1. 환경 설정
```bash
# uv로 가상환경 생성 (pip 미설치 환경)
uv venv .venv
uv pip install django --python .venv/bin/python

# Django 프로젝트/앱 생성
.venv/bin/python -m django startproject config .
.venv/bin/python manage.py startapp budget
```

### 2. 모델 정의 (`budget/models.py`)
- `Category`: 수입/지출 카테고리 (이름, 유형, 아이콘, 색상)
- `Transaction`: 거래 내역 (제목, 금액, 유형, 카테고리FK, 날짜, 메모)

### 3. 대시보드 (`views.py → dashboard`)
- URL 파라미터로 년/월 선택 → `filter(date__year=year, date__month=month)`
- `aggregate(Sum('amount'))` 로 수입/지출 합계 계산
- 카테고리별 지출 집계 → Chart.js 도넛 차트 데이터 전달

### 4. 거래 내역 필터 (`views.py → transaction_list`)
- GET 파라미터: `q` (검색어), `type` (수입/지출), `category` (카테고리ID)
- QuerySet 체이닝으로 복합 필터 적용

### 5. CRUD
- `TransactionCreateView` / `UpdateView` / `DeleteView` 패턴
- `TransactionForm` 에 Bootstrap 위젯 클래스 적용

---

## 실행 방법

```bash
# 의존성 설치
uv venv .venv
uv pip install -r requirements.txt --python .venv/bin/python

# DB 마이그레이션
.venv/bin/python manage.py migrate

# 샘플 데이터 생성
.venv/bin/python manage.py seed_data

# 관리자 계정 생성
.venv/bin/python manage.py createsuperuser

# 서버 실행
.venv/bin/python manage.py runserver 0.0.0.0:8000
```

접속: http://localhost:8000  
관리자: http://localhost:8000/admin

---

## 화면 구성

| 페이지 | URL | 설명 |
|--------|-----|------|
| 대시보드 | `/` | 월별 수입/지출/잔액 + 파이차트 + 최근 내역 |
| 거래 내역 | `/transactions/` | 전체 목록 + 검색/필터 |
| 거래 추가 | `/transactions/create/` | 새 거래 입력 폼 |
| 거래 수정 | `/transactions/<id>/update/` | 기존 거래 수정 |
| 거래 삭제 | `/transactions/<id>/delete/` | 삭제 확인 |
| Django 관리자 | `/admin/` | 관리자 페이지 |
