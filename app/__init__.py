import logging
import os
from flask import Flask
from app import banco
from app.rotas import bp as rotas_bp


def _configurar_logs():
    logger_estoque = logging.getLogger("estoque")
    if not logger_estoque.handlers:
        handler = logging.StreamHandler()
        formato = logging.Formatter(
            "[%(asctime)s] %(levelname)s [%(name)s]: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        handler.setFormatter(formato)
        logger_estoque.addHandler(handler)
        logger_estoque.setLevel(logging.INFO)


def _formatar_qtd(valor):
    try:
        numero = float(valor)
        return f"{numero:g}".replace(".", ",")
    except (TypeError, ValueError):
        return valor


def _formatar_data_br(valor):
    if not valor:
        return "—"
    partes = str(valor)[:10].split("-")
    if len(partes) == 3:
        return f"{partes[2]}/{partes[1]}/{partes[0]}"
    return valor


def create_app(test_config=None):
    _configurar_logs()
    app = Flask(__name__, instance_relative_config=True)
    os.makedirs(app.instance_path, exist_ok=True)

    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY", "dev-lanchonete-chave"),
        DATABASE=os.path.join(app.instance_path, "estoque_lanchonete.db"),
    )

    if test_config is not None:
        app.config.update(test_config)

    banco.init_app(app)
    app.jinja_env.filters["qtd"] = _formatar_qtd
    app.jinja_env.filters["data_br"] = _formatar_data_br
    app.register_blueprint(rotas_bp)

    with app.app_context():
        banco.init_db()

    return app
