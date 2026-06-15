from fastapi import APIRouter
from fastapi import HTTPException
from fastapi.responses import RedirectResponse

from app.redis_client import redis_client

router = APIRouter()


@router.get("/{code}")
def redirect_url(code: str):

    original_url = redis_client.get(code)

    if not original_url:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found",
        )

    # Increment click counter
    redis_client.incr(f"clicks:{code}")

    return RedirectResponse(url=original_url)


@router.get("/stats/{code}")
def get_stats(code: str):

    original_url = redis_client.get(code)

    if not original_url:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found",
        )

    clicks = redis_client.get(f"clicks:{code}")

    return {
        "short_code": code,
        "original_url": original_url,
        "clicks": int(clicks) if clicks else 0,
    }