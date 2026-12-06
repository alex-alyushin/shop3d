from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from api.db import lifespan
from api.routers import cart

app = FastAPI(lifespan=lifespan)

app.include_router(cart.router)

app.mount("/", StaticFiles(directory="../frontend/dist", html=True), name="frontend")
