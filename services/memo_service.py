"""비즈니스 로직 계층 (검증 등)."""
from repositories.memo_repository import MemoRepository


class MemoService:
    def __init__(self, repo: MemoRepository):
        self.repo = repo

    def list_memos(self):
        return self.repo.list_all()

    def get_memo(self, memo_id: int):
        return self.repo.get(memo_id)

    def create_memo(self, title: str, content: str):
        title = (title or "").strip()
        if not title:
            raise ValueError("제목은 필수입니다.")
        return self.repo.create(title=title, content=content or "")

    def update_memo(self, memo_id: int, title: str, content: str):
        title = (title or "").strip()
        if not title:
            raise ValueError("제목은 필수입니다.")
        return self.repo.update(memo_id, title, content or "")

    def delete_memo(self, memo_id: int) -> bool:
        return self.repo.delete(memo_id)
