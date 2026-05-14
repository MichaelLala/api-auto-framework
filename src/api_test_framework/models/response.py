from typing import Any

import httpx
from pydantic import BaseModel, ConfigDict, Field


class ApiResponse(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)

    status_code: int
    elapsed_ms: float = Field(ge=0)
    url: str
    headers: dict[str, str]
    response: httpx.Response

    @property
    def text(self) -> str:
        return self.response.text

    def json(self) -> Any:
        return self.response.json()
