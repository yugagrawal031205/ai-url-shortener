from pydantic import BaseModel


class URLRequest(BaseModel):
    url: str


class URLResponse(BaseModel):
    short_code: str
    short_url: str


class SummaryRequest(BaseModel):
    url: str