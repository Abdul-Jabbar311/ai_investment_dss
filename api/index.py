# Vercel serverless entrypoint for FastAPI app
# Vercel requires an ASGI callable named `app` at module level.
# This file imports the existing FastAPI `app` defined in api.py

from api import app

# No additional code needed — Vercel's Python builder will use `app` as the ASGI app.
