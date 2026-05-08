"""앱 엔트리. uvicorn main:app --reload"""
from fastapi import FastAPI

from database import init_db
from routers.memo_router import router as memo_router

app = FastAPI(title="Memo App")
app.include_router(memo_router)


@app.on_event("startup")
def on_startup():
    init_db()
