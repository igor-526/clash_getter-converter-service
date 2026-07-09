from pydantic import BaseModel


class ConvertInDto(BaseModel):
    name: str | None = None
    out_type: str | None = None
    raw: str


class ConvertOutDto(BaseModel):
    protocol: str
    result: str
