from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


async def validation_exception_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    return JSONResponse(
        status_code=400,
        content={
            "detail": "Los datos enviados no son válidos.",
            "errors": [
                {
                    "field": ".".join(str(part) for part in error["loc"][1:]),
                    "message": "Revise este dato.",
                }
                for error in exc.errors()
            ],
        },
    )
