# 💰 Smart Budget Tracker

Django 6.0 기반 개인 지출 관리 웹 애플리케이션

## 기능
- 월별 수입/지출/잔액 대시보드
- 카테고리별 지출 파이차트 (Chart.js)
- 거래 내역 CRUD (추가/수정/삭제)
- 유형·카테고리·검색어 필터

## 기술 스택
- Python 3.12 + Django 6.0.4
- SQLite3 (Django ORM)
- Bootstrap 5.3 Dark Theme + Chart.js 4.4

## 실행 방법

```bash
uv venv .venv
uv pip install -r requirements.txt --python .venv/bin/python
.venv/bin/python manage.py migrate
.venv/bin/python manage.py seed_data   # 샘플 데이터
.venv/bin/python manage.py runserver 0.0.0.0:8000
```

접속: http://localhost:8000  
관리자: http://localhost:8000/admin (admin / admin1234)
