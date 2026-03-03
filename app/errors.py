from fastapi import HTTPException

class AppError(HTTPException):
    def __init__(self, status_code: int, code: str, message: str, detail: list | None = None):
        self.code = code
        self.message = message
        self.detail = detail or []

        # tetap set detail ala HTTPException (optional, tapi aman)
        super().__init__(
            status_code=status_code,
            detail={
                "success": False,
                "error": {
                    "code": self.code,
                    "message": self.message,
                    "detail": self.detail,
                },
            },
        )