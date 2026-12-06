from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from pymongo import AsyncMongoClient
from pymongo.asynchronous.database import AsyncDatabase

from api.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    client = AsyncMongoClient(settings.mongodb_uri)
    await client.admin.command("ping")
    db = client[settings.mongodb_db]
    await db.carts.create_index("user_id", unique=True)
    app.state.db = db
    yield
    await client.close()


def get_db(request: Request) -> AsyncDatabase:
    return request.app.state.db
