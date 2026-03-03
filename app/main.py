from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from app.routers import users
from app.errors import AppError

app = FastAPI(
    title="Training API",
    version="1.0.0",
    description="API interkoneksi data",
)

# --- Exception Handlers ---

@app.exception_handler(AppError)
async def app_error_handler(request: Request, exc: AppError):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error": {
                "code": exc.code,
                "message": exc.message,
                "detail": exc.detail,
            },
            "meta": {
                "path": str(request.url.path),
                "request_id": request.headers.get("X-Request-ID", ""),
            },
        },
    )

@app.exception_handler(RequestValidationError)
async def validation_error_handler(request: Request, exc: RequestValidationError):
    detail = []
    for err in exc.errors():
        # contoh loc: ('body', 'email') -> jadi 'email'
        loc_parts = [str(x) for x in err.get("loc", []) if x != "body"]
        loc = ".".join(loc_parts) if loc_parts else ""
        detail.append(
            {
                "field": loc,
                "issue": err.get("msg", "Validation failed"),
            }
        )

    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "Input tidak valid",
                "detail": detail,
            },
            "meta": {"path": str(request.url.path)},
        },
    )

# --- Routers ---

app.include_router(
    users.router,
    prefix="/v1",
    tags=["users"],
)

# --- Basic Endpoints ---

@app.get("/")
def root():
    return {"message": "API is running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}