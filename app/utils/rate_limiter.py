from fastapi import HTTPException, Request

from app.redis_client import redis_client


def check_rate_limit(request: Request):

    client_ip = request.client.host

    key = f"rate_limit:{client_ip}"

    current = redis_client.get(key)

    if current is None:

        redis_client.setex(
            key,
            60,
            1,
        )

        return

    if int(current) >= 10:

        raise HTTPException(
            status_code=429,
            detail="Rate limit exceeded. Try again later.",
        )

    redis_client.incr(key)