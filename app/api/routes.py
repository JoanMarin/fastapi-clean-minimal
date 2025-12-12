from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from app.schemas.user import UserCreate, UserRead
from app.api.deps import get_user_service
from app.services.user_service import UserService


router = APIRouter(prefix="/users", tags=["users"])


@router.post("/", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate, service: UserService = Depends(get_user_service)):
    try:
        user = service.create_user(payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    return user


@router.get("/", response_model=List[UserRead])
def list_users(
    offset: int = 0, limit: int = 100, service: UserService = Depends(get_user_service)
):
    return service.list_users(offset=offset, limit=limit)


@router.get("/{user_id}", response_model=UserRead)
def get_user(user_id: int, service: UserService = Depends(get_user_service)):
    user = service.get_user(user_id)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user
