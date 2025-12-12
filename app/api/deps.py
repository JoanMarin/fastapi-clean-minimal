from fastapi import Depends
from sqlmodel import Session
from app.db.session import get_session
from app.repositories.user_repo import UserRepository
from app.services.user_service import UserService


# dependency for repositories
def get_user_repo(session: Session = Depends(get_session)) -> UserRepository:
    return UserRepository(session=session)


# dependency for services
def get_user_service(repo: UserRepository = Depends(get_user_repo)) -> UserService:
    return UserService(repo=repo)
