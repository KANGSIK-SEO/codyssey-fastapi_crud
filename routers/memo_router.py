"""요청/응답·화면 전환만 담당."""
from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from starlette.status import HTTP_303_SEE_OTHER

from database import get_db
from repositories.memo_repository import MemoRepository
from services.memo_service import MemoService

router = APIRouter()
templates = Jinja2Templates(directory="templates")


def get_service(db: Session = Depends(get_db)) -> MemoService:
    return MemoService(MemoRepository(db))


@router.get("/")
def home(request: Request):
    return templates.TemplateResponse(request, "home.html")


@router.get("/memos")
def list_memos(request: Request, svc: MemoService = Depends(get_service)):
    memos = svc.list_memos()
    return templates.TemplateResponse(request, "list.html", {"memos": memos})


@router.get("/memos/new")
def new_form(request: Request):
    return templates.TemplateResponse(
        request, "form.html", {"memo": None, "action": "/memos/new", "error": None})


@router.post("/memos/new")
def create(
    request: Request,
    title: str = Form(""),
    content: str = Form(""),
    svc: MemoService = Depends(get_service),
):
    try:
        svc.create_memo(title, content)
    except ValueError as e:
        return templates.TemplateResponse(
            request, "form.html",
            {"memo": {"title": title, "content": content, "id": None},
             "action": "/memos/new", "error": str(e)},
            status_code=400,
        )
    return RedirectResponse(url="/memos", status_code=HTTP_303_SEE_OTHER)


@router.get("/memos/{memo_id}")
def detail(request: Request, memo_id: int, svc: MemoService = Depends(get_service)):
    memo = svc.get_memo(memo_id)
    if memo is None:
        return templates.TemplateResponse(request, "not_found.html", status_code=404)
    return templates.TemplateResponse(request, "detail.html", {"memo": memo})


@router.get("/memos/{memo_id}/edit")
def edit_form(request: Request, memo_id: int, svc: MemoService = Depends(get_service)):
    memo = svc.get_memo(memo_id)
    if memo is None:
        return templates.TemplateResponse(request, "not_found.html", status_code=404)
    return templates.TemplateResponse(
        request, "form.html",
        {"memo": memo, "action": f"/memos/{memo_id}/edit", "error": None},
    )


@router.post("/memos/{memo_id}/edit")
def update(
    request: Request,
    memo_id: int,
    title: str = Form(""),
    content: str = Form(""),
    svc: MemoService = Depends(get_service),
):
    try:
        svc.update_memo(memo_id, title, content)
    except ValueError as e:
        memo = svc.get_memo(memo_id)
        return templates.TemplateResponse(
            request, "form.html",
            {"memo": memo, "action": f"/memos/{memo_id}/edit", "error": str(e)},
            status_code=400,
        )
    return RedirectResponse(url=f"/memos/{memo_id}", status_code=HTTP_303_SEE_OTHER)


@router.post("/memos/{memo_id}/delete")
def delete(memo_id: int, svc: MemoService = Depends(get_service)):
    svc.delete_memo(memo_id)
    return RedirectResponse(url="/memos", status_code=HTTP_303_SEE_OTHER)
