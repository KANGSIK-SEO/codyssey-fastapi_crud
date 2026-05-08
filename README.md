# FastAPI CRUD — 메모 앱

## 구조 (레이어 분리)

```
main.py                     # FastAPI 앱 엔트리
database.py                 # DB 엔진/세션/Depends
models/memo.py              # SQLAlchemy ORM 모델
repositories/memo_repository.py  # DB 접근 (Repository)
services/memo_service.py    # 비즈니스 로직 (제목 검증 등)
routers/memo_router.py      # 요청·응답·화면 전환만
templates/                  # Jinja2 SSR 템플릿
```

## 실행

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
# http://localhost:8000
```

## 화면 흐름

| URL | 메서드 | 역할 |
|---|---|---|
| `/` | GET | 홈 (앱 설명 + 링크) |
| `/memos` | GET | 목록 (최신순) |
| `/memos/new` | GET/POST | 등록 폼 / 등록 처리 |
| `/memos/{id}` | GET | 상세 |
| `/memos/{id}/edit` | GET/POST | 수정 폼 / 수정 처리 |
| `/memos/{id}/delete` | POST | 삭제 |

## PRG 패턴

등록·수정·삭제 후 `RedirectResponse(status_code=303)` 으로 리다이렉트. 새로고침해도 중복 요청 안 발생.

## DB

SQLite 파일 (`database.db`). 스타트업 시 `Base.metadata.create_all`로 자동 생성. DB 브라우저로 직접 확인 가능.

## 다음 미션 (Auth) 와의 연결

이 코드 위에 `auth/` 모듈 추가 + `/login`, `/logout` 라우트 + `Depends(current_user)` 가드 + 모델 추가(User, Note 등으로 1:N 관계 도입) 예정.
