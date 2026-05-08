"""DB 접근 계층."""
from sqlalchemy.orm import Session

from models.memo import Memo


class MemoRepository:
    def __init__(self, db: Session):
        self.db = db

    def list_all(self):
        return self.db.query(Memo).order_by(Memo.created_at.desc()).all()

    def get(self, memo_id: int):
        return self.db.query(Memo).filter(Memo.id == memo_id).first()

    def create(self, title: str, content: str) -> Memo:
        memo = Memo(title=title, content=content)
        self.db.add(memo)
        self.db.commit()
        self.db.refresh(memo)
        return memo

    def update(self, memo_id: int, title: str, content: str):
        memo = self.get(memo_id)
        if memo is None:
            return None
        memo.title = title
        memo.content = content
        self.db.commit()
        self.db.refresh(memo)
        return memo

    def delete(self, memo_id: int) -> bool:
        memo = self.get(memo_id)
        if memo is None:
            return False
        self.db.delete(memo)
        self.db.commit()
        return True
