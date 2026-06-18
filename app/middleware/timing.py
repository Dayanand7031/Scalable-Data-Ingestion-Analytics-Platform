import time
from fastapi import Request


async def timing_middleware(
    request: Request,
    call_next
):

    start = time.perf_counter()

    response = await call_next(request)

    duration = (
        time.perf_counter() - start
    ) * 1000

    response.headers[
        "X-Response-Time"
    ] = f"{duration:.2f} ms"

    print(
        f"{request.url.path} "
        f"-> {duration:.2f} ms"
    )

    return response