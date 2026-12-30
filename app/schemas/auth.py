from typing import Annotated

from pydantic import BaseModel, StringConstraints

Username = Annotated[str, StringConstraints(strip_whitespace=True, to_lower=True, min_length=3, max_length=50)]
Password = Annotated[str, StringConstraints(min_length=8, max_length=128)]


class LoginRequest(BaseModel):
    username: Username
    password: Password


class UserResponse(BaseModel):
    id: int
    username: str

    class Config:
        from_attributes = True