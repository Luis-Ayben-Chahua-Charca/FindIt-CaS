from fastapi import Header, HTTPException


def require_university_session(x_university_session: str | None = Header(default=None)) -> str:
    if not x_university_session:
        raise HTTPException(
            status_code=401,
            detail="Debe iniciar sesión con una cuenta universitaria.",
        )
    return x_university_session
