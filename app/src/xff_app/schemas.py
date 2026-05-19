from pydantic import BaseModel, Field


class HeaderView(BaseModel):
    name: str
    value: str | None


class ForwardedForNode(BaseModel):
    index: int = Field(..., examples=[1])
    ip: str = Field(..., examples=["172.28.0.11"])


class RequestDebugResponse(BaseModel):
    service: str
    method: str
    path: str
    client_host: str | None
    x_forwarded_for_raw: str | None
    x_forwarded_for_chain: list[ForwardedForNode]
    headers: list[HeaderView]


class HealthResponse(BaseModel):
    status: str