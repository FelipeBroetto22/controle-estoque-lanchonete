import pytest
from app import create_app
from app.banco import init_db


@pytest.fixture
def app(tmp_path):
    caminho_banco = tmp_path / "estoque_teste.db"
    aplicacao = create_app(
        {
            "TESTING": True,
            "DATABASE": str(caminho_banco),
            "SECRET_KEY": "chave-teste",
        }
    )
    with aplicacao.app_context():
        init_db()
        yield aplicacao


@pytest.fixture
def client(app):
    return app.test_client()
