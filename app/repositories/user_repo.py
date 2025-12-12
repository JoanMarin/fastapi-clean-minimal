from sqlmodel import Session, select
from typing import Optional, List
from app.domain.models import User


class UserRepository:
    def __init__(self, session: Session):
        self.session = session

    def create(self, *, user: User) -> User:
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)

        return user

    def get_by_id(self, user_id: int) -> Optional[User]:
        return self.session.get(User, user_id)

    def list(self, offset: int = 0, limit: int = 100) -> List[User]:
        statement = select(User).offset(offset).limit(limit)

        return list(self.session.exec(statement))

    def get_by_username(self, username: str) -> Optional[User]:
        statement = select(User).where(User.username == username)

        return self.session.exec(statement).first()
