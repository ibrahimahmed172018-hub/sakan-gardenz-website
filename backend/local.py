"""Local development: the API plus the static site on one server.

    uvicorn backend.local:app --reload

Then open http://localhost:8000 (site) and http://localhost:8000/api/docs (API).
On Vercel the site is served from public/ directly and this file is not used.
"""

from pathlib import Path

from fastapi.staticfiles import StaticFiles

from backend.main import app

PUBLIC = Path(__file__).resolve().parent.parent / "public"
app.mount("/", StaticFiles(directory=PUBLIC, html=True), name="site")
