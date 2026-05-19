from fastapi import FastAPI, Request

from .schemas import HealthResponse, RequestDebugResponse
from .services import ForwardedForParser, HeaderSanitizer, RequestDebugService

app = FastAPI(
    title="X-Forwarded-For Chain Demo",
    description="Test application that shows sanitized X-Forwarded-For chain.",
    version="0.1.0",
)

debug_service = RequestDebugService(
    forwarded_for_parser=ForwardedForParser(),
    header_sanitizer=HeaderSanitizer(),
)


@app.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    return HealthResponse(status="ok")


@app.api_route(
    "/{path:path}",
    methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    response_model=RequestDebugResponse,
)
async def debug_request(request: Request, path: str) -> RequestDebugResponse:
    x_forwarded_for_raw = request.headers.get("x-forwarded-for")

    return RequestDebugResponse(
        service="xff-app",
        method=request.method,
        path="/" + path,
        client_host=request.client.host if request.client else None,
        x_forwarded_for_raw=x_forwarded_for_raw,
        x_forwarded_for_chain=debug_service.parse_x_forwarded_for(x_forwarded_for_raw),
        headers=debug_service.collect_headers(request.headers),
    )