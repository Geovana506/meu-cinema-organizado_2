import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.filmes import models as filmes_models
from app.filmes.controller import router as filmes_router
from app.usuarios import models as usuarios_models
from app.usuarios.controller import router as usuarios_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Cria as tabelas caso ainda não existam.
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Meu Cinema Organizado",
    description="API para organizar meu catálogo pessoal de filmes",
    version="0.1.0",
    lifespan=lifespan,
)

origins = [
    origin.strip()
    for origin in os.getenv("ENDERECO_DO_APP", "").split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_origin_regex=r"^https?://(localhost|127\.0\.0\.1)(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(usuarios_router)
app.include_router(filmes_router)


@app.get("/")
def read_root():
    return {"mensagem": "Bem-vindo à API do Meu Cinema Organizado!"}
