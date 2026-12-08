"""App settings read from environment variables.

Set them locally in your shell (or a .env you load yourself) and on Vercel
from Project → Settings → Environment Variables.
"""

import os
from dataclasses import dataclass, field


def _list(name: str, default: str = "") -> list[str]:
    return [v.strip() for v in os.getenv(name, default).split(",") if v.strip()]


@dataclass(frozen=True)
class Settings:
    app_name: str = "Sakan Gardenz API"
    # "development" locally, "production" on Vercel (VERCEL_ENV is set there automatically)
    environment: str = os.getenv("VERCEL_ENV", os.getenv("APP_ENV", "development"))
    # Extra origins allowed to call the API from a browser (comma separated).
    # Same-origin calls from the site itself never need this.
    cors_origins: list[str] = field(default_factory=lambda: _list("CORS_ORIGINS"))
    # Sales WhatsApp number in international format, without "+"
    sales_whatsapp: str = os.getenv("SALES_WHATSAPP", "201289449407")

    @property
    def is_production(self) -> bool:
        return self.environment == "production"


settings = Settings()
