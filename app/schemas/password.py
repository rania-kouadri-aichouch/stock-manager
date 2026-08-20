from pydantic import BaseModel, EmailStr


class ChangePasswordRequest(BaseModel):
    old_password: str
    new_password: str


class ForgotPasswordRequest(BaseModel):
    email: EmailStr


class ForgotPasswordResponse(BaseModel):
    reset_token: str  # en dev on le renvoie directement ; en prod on l'enverrait par email


class ResetPasswordRequest(BaseModel):
    reset_token: str
    new_password: str