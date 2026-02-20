from fastapi import FastAPI, Request, HTTPException
from rate_limiter import check_rate_limit, CAPACITY
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/")
async def home():
    return {"message": "RateGuard is running"}



@app.get("/limited")
async def limited(request: Request):
    allowed, remaining = await check_rate_limit(request)

    headers = {
        "X-RateLimit-Limit": str(CAPACITY),
        "X-RateLimit-Remaining": str(int(remaining))
    }

    if not allowed:
        headers["Retry-After"] = "1"
        return JSONResponse(
            status_code=429,
            content={"detail": "Too Many Requests"},
            headers=headers
        )

    return JSONResponse(
        status_code=200,
        content={
            "message": "Request allowed",
            "remaining_tokens": remaining
        },
        headers=headers
    )