from fastapi import FastAPI, Depends, Request, Response
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from fastapi.responses import JSONResponse

from auth import verify_api_key
from data_fetcher import fetch_sector_news
from analyzer import analyze_market

app = FastAPI(
    title="Market Analysis API",
    description="AI-powered Indian sector market analysis",
    version="1.0.0"
)

# ---------------- RATE LIMITER ----------------
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={"detail": "Rate limit exceeded"}
    )

# ---------------- ENDPOINT ----------------
@app.get("/analyze/{sector}")
@limiter.limit("5/minute")
async def analyze_sector(
    sector: str,                       # ✅ FIRST
    request: Request,                  # ✅ REQUIRED by SlowAPI
    api_key: str = Depends(verify_api_key)  # ✅ SECURITY
):
    data = fetch_sector_news(sector)
    analysis_md = analyze_market(data)

    return Response(
        content=analysis_md,
        media_type="text/markdown"
    )
