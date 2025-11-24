from contextlib import asynccontextmanager

import dotenv
dotenv.load_dotenv()
from app.database.engine import create_db


import uvicorn
from fastapi import FastAPI
from app.routes import users, status


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db()
    yield
app = FastAPI(lifespan=lifespan)
app.include_router(users.router)
app.include_router(status.router)



if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)