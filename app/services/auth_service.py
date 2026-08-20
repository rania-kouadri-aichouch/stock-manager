from fastapi import HTTPException, status

from app.core.security import hash_password, verify_password, create_access_token
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate, UserLogin


class AuthService:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def register(self, data: UserCreate):
        if self.repository.get_by_email(data.email):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, detail="Email already registered"
            )
        hashed = hash_password(data.password)
        return self.repository.create(email=data.email, hashed_password=hashed)

    def login(self, data: UserLogin) -> str:
        user = self.repository.get_by_email(data.email)
        if not user or not verify_password(data.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials"
            )
        return create_access_token(subject=str(user.id))


    def change_password(self, user, data):
        if not verify_password(data.old_password, user.hashed_password):
            raise HTTPException(status_code=400, detail="Old password is incorrect")
        new_hash = hash_password(data.new_password)
        return self.repository.update_password(user, new_hash)

    def forgot_password(self, email: str) -> str:
        user = self.repository.get_by_email(email)
        if not user:
            # On ne révèle pas si l'email existe ou non (sécurité)
            raise HTTPException(status_code=404, detail="If the email exists, a reset token was generated")
        from app.core.security import create_reset_token
        return create_reset_token(subject=str(user.id))

    def reset_password(self, reset_token: str, new_password: str):
        from app.core.security import decode_reset_token
        try:
            payload = decode_reset_token(reset_token)
        except ValueError:
            raise HTTPException(status_code=400, detail="Invalid or expired reset token")
        user = self.repository.get_by_id(payload["sub"])
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        new_hash = hash_password(new_password)
        return self.repository.update_password(user, new_hash)