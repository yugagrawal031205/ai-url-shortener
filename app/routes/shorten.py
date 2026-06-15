import secrets

from fastapi import APIRouter

from app.schemas import URLRequest, URLResponse
from app.redis_client import redis_client
from fastapi import Request
from app.utils.rate_limiter import check_rate_limit

router = APIRouter()


@router.post("/shorten", response_model=URLResponse)
def shorten_url(
    request: Request,
    data: URLRequest,
):
    
    check_rate_limit(request)

    short_code = secrets.token_urlsafe(4)

    redis_client.set(
        short_code,
        data.url,
    )

    return URLResponse(
        short_code=short_code,
        short_url=f"http://localhost:8000/{short_code}",
    )