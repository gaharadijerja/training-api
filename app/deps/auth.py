from fastapi import Header
from app.errors import AppError

def require_token(authorization: str | None = Header(default=None)):
    """
    Cek header Authorization: Bearer <token>
    """
    if not authorization:
        raise AppError(
            status_code=401,
            code="UNAUTHORIZED",
            message="Authorization header tidak ada",
            detail=[]
        )

    parts = authorization.split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        raise AppError(
            status_code=401,
            code="UNAUTHORIZED",
            message="Format Authorization harus: Bearer <token>",
            detail=[]
        )

    token = parts[1]
    return {"user_id": 1, "token": token}