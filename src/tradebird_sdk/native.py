"""Native provider endpoints; no provider SDK is required by the Tradebird SDK."""

from dataclasses import dataclass, field
from typing import Literal

Provider = Literal["google", "anthropic", "openai"]


@dataclass(frozen=True)
class NativeModelConnection:
    base_url: str
    headers: dict[str, str] = field(repr=False)

    def provider_url(self, provider: Provider) -> str:
        if provider not in ("google", "anthropic", "openai"):
            raise ValueError("Unsupported native provider")
        return self.base_url + "/" + provider
