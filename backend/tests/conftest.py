
import os

# Configurações exclusivas para os testes.
os.environ["DATABASE_URL"] = "sqlite:///./teste.db"
os.environ["SECRET_KEY"] = "chave-secreta-exclusiva-para-testes-com-mais-de-32-caracteres"

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.database import Base, engine


@pytest.fixture
def client():
    # Cria um banco limpo antes de cada teste.
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    with TestClient(app) as test_client:
        yield test_client

    # Limpa as tabelas depois de cada teste.
    Base.metadata.drop_all(bind=engine)
