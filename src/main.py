from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from api import api_router
from core.exceptions import ClientError
from core.settings import settings


def create_app() -> FastAPI:
    app = FastAPI(debug=settings.debug, title=settings.swagger_title)
    cors_allowed_origins = settings.cors_allowed_origins

    if cors_allowed_origins:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=cors_allowed_origins,
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )

    app.include_router(api_router)

    @app.exception_handler(ClientError)
    async def client_error_handler(_: Request, exc: ClientError) -> JSONResponse:
        return JSONResponse({"detail": str(exc)}, status_code=400)

    @app.exception_handler(RequestValidationError)
    async def request_validation_error_handler(
        _: Request, exc: RequestValidationError
    ) -> JSONResponse:
        return JSONResponse({"detail": "Invalid request body"}, status_code=400)

    return app


app = create_app()
