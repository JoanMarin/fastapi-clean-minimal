from app.repositories.user_repo import UserRepository
from app.schemas.user import UserCreate
from app.domain.models import User


class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def create_user(self, payload: UserCreate) -> User:
        # aquí podrías agregar validaciones de dominio
        if self.repo.get_by_username(payload.username):
            raise ValueError("username already exists")

        user = User(username=payload.username, email=payload.email)

        return self.repo.create(user=user)

    def get_user(self, user_id: int) -> User | None:
        return self.repo.get_by_id(user_id)

    def list_users(self, offset: int = 0, limit: int = 100):
        return self.repo.list(offset=offset, limit=limit)
