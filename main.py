from contextlib import asynccontextmanager

from fastapi import FastAPI

from users.views import router as users_router
from core.models import db_helper, Base
from items_view import router as items_router
from api.v1 import router as v1_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with db_helper.engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(v1_router, prefix="/api/v1")
app.include_router(users_router)
app.include_router(items_router)


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/")
async def say_hello(name: str = "World"):
    name.strip().title()
    return {"message": f"Hello {name}"}


# if __name__ == "__main__":
#     uvicorn.run("main:app", reload=True)
