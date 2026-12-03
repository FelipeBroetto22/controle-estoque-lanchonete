from datetime import date, timedelta
import logging
import sqlite3
from app.banco import get_db

logger = logging.getLogger("estoque")


class ErroRegraNegocio(ValueError):
    pass


def _converter_data(valor):
    if valor is None or valor == "":
        return None
    if isinstance(valor, date):
        return valor
    try:
        return date.fromisoformat(str(valor).strip())
    except ValueError as erro:
        raise ErroRegraNegocio("Data de validade em formato inválido.") from erro


def _converter_numero(valor, nome_campo):
    try:
        return float(str(valor).replace(",", "."))
    except (TypeError, ValueError) as erro:
        raise ErroRegraNegocio(f"Valor inválido para {nome_campo}.") from erro


def criar_categoria(nome):
    nome_limpo = (nome or "").strip()
    if not nome_limpo:
        raise ErroRegraNegocio("Informe o nome da categoria.")
    db = get_db()
    try:
        cursor = db.execute("INSERT INTO categorias (nome) VALUES (?)", (nome_limpo,))
        db.commit()
        logger.info("Categoria criada: %s (id=%s)", nome_limpo, cursor.lastrowid)
        return cursor.lastrowid
    except sqlite3.IntegrityError as erro:
        raise ErroRegraNegocio("Já existe uma categoria com esse nome.") from erro


def listar_categorias():
    db = get_db()
    linhas = db.execute("SELECT id, nome FROM categorias ORDER BY nome").fetchall()
    return [dict(linha) for linha in linhas]


def atualizar_categoria(categoria_id, nome):
    nome_limpo = (nome or "").strip()
    if not nome_limpo:
        raise ErroRegraNegocio("Informe o nome da categoria.")
    db = get_db()
    try:
        cursor = db.execute(
            "UPDATE categorias SET nome = ? WHERE id = ?", (nome_limpo, categoria_id)
        )
        if cursor.rowcount == 0:
            raise ErroRegraNegocio("Categoria não encontrada.")
        db.commit()
    except sqlite3.IntegrityError as erro:
        raise ErroRegraNegocio("Já existe uma categoria com esse nome.") from erro


def excluir_categoria(categoria_id):
    db = get_db()
    em_uso = db.execute(
        "SELECT COUNT(*) AS total FROM insumos WHERE categoria_id = ?", (categoria_id,)
    ).fetchone()["total"]
    if em_uso > 0:
        logger.warning(
            "Bloqueio ao excluir categoria id=%s: possui %s insumo(s)",
            categoria_id,
            em_uso,
        )
        raise ErroRegraNegocio(
            "Não é possível excluir uma categoria que já possui insumos cadastrados."
        )
    db.execute("DELETE FROM categorias WHERE id = ?", (categoria_id,))
    db.commit()


def criar_fornecedor(nome, telefone=""):
    nome_limpo = (nome or "").strip()
    telefone_limpo = (telefone or "").strip()
    if not nome_limpo:
        raise ErroRegraNegocio("Informe o nome do fornecedor.")
    db = get_db()
    cursor = db.execute(
        "INSERT INTO fornecedores (nome, telefone) VALUES (?, ?)",
        (nome_limpo, telefone_limpo),
    )
    db.commit()
    logger.info("Fornecedor criado: %s (id=%s)", nome_limpo, cursor.lastrowid)
    return cursor.lastrowid


def listar_fornecedores():
    db = get_db()
    linhas = db.execute(
        "SELECT id, nome, telefone FROM fornecedores ORDER BY nome"
    ).fetchall()
    return [dict(linha) for linha in linhas]


def atualizar_fornecedor(fornecedor_id, nome, telefone=""):
    nome_limpo = (nome or "").strip()
    telefone_limpo = (telefone or "").strip()
    if not nome_limpo:
        raise ErroRegraNegocio("Informe o nome do fornecedor.")
    db = get_db()
    cursor = db.execute(
        "UPDATE fornecedores SET nome = ?, telefone = ? WHERE id = ?",
        (nome_limpo, telefone_limpo, fornecedor_id),
    )
    if cursor.rowcount == 0:
        raise ErroRegraNegocio("Fornecedor não encontrado.")
    db.commit()


def excluir_fornecedor(fornecedor_id):
    db = get_db()
    em_uso = db.execute(
        "SELECT COUNT(*) AS total FROM insumos WHERE fornecedor_id = ?",
        (fornecedor_id,),
    ).fetchone()["total"]
    if em_uso > 0:
        logger.warning(
            "Bloqueio ao excluir fornecedor id=%s: possui %s insumo(s)",
            fornecedor_id,
            em_uso,
        )
        raise ErroRegraNegocio(
            "Não é possível excluir um fornecedor vinculado a insumos."
        )
    db.execute("DELETE FROM fornecedores WHERE id = ?", (fornecedor_id,))
    db.commit()


def criar_insumo(
    nome,
    unidade,
    categoria_id,
    estoque_minimo=0.0,
    perecivel=False,
    fornecedor_id=None,
):
    nome_limpo = (nome or "").strip()
    unidade_limpa = (unidade or "").strip()
    if not nome_limpo:
        raise ErroRegraNegocio("Informe o nome do insumo.")
    if not unidade_limpa:
        raise ErroRegraNegocio("Informe a unidade de medida (ex.: kg, un, L).")

    minimo = _converter_numero(estoque_minimo, "estoque mínimo")
    if minimo < 0:
        logger.warning(
            "RN03 violada no cadastro de '%s': estoque_minimo=%s", nome_limpo, minimo
        )
        raise ErroRegraNegocio("O estoque mínimo não pode ser negativo (RN03).")

    fornecedor_val = int(fornecedor_id) if fornecedor_id else None
    db = get_db()
    try:
        cursor = db.execute(
            """
            INSERT INTO insumos (nome, unidade, estoque_minimo, perecivel, categoria_id, fornecedor_id)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                nome_limpo,
                unidade_limpa,
                minimo,
                1 if perecivel else 0,
                int(categoria_id),
                fornecedor_val,
            ),
        )
        db.commit()
        logger.info("Insumo cadastrado: %s (id=%s)", nome_limpo, cursor.lastrowid)
        return cursor.lastrowid
    except sqlite3.IntegrityError as erro:
        raise ErroRegraNegocio("Categoria ou fornecedor inválido.") from erro


def calcular_saldo(insumo_id):
    db = get_db()
    linha = db.execute(
        """
        SELECT
            COALESCE(SUM(CASE WHEN tipo = 'ENTRADA' THEN quantidade ELSE 0 END), 0) -
            COALESCE(SUM(CASE WHEN tipo IN ('SAIDA', 'PERDA') THEN quantidade ELSE 0 END), 0)
            AS saldo
        FROM movimentacoes
        WHERE insumo_id = ?
        """,
        (insumo_id,),
    ).fetchone()
    return round(float(linha["saldo"]), 4)


def obter_insumo(insumo_id):
    db = get_db()
    linha = db.execute(
        """
        SELECT i.*, c.nome AS categoria_nome, f.nome AS fornecedor_nome
        FROM insumos i
        JOIN categorias c ON c.id = i.categoria_id
        LEFT JOIN fornecedores f ON f.id = i.fornecedor_id
        WHERE i.id = ?
        """,
        (insumo_id,),
    ).fetchone()
    if linha is None:
        return None
    dados = dict(linha)
    dados["perecivel"] = bool(dados["perecivel"])
    dados["saldo_atual"] = calcular_saldo(insumo_id)
    dados["abaixo_do_minimo"] = dados["saldo_atual"] <= dados["estoque_minimo"]
    return dados


def listar_insumos(busca=""):
    db = get_db()
    termo = f"%{(busca or '').strip()}%"
    linhas = db.execute(
        """
        SELECT
            i.*,
            c.nome AS categoria_nome,
            f.nome AS fornecedor_nome,
            COALESCE(SUM(CASE WHEN m.tipo = 'ENTRADA' THEN m.quantidade ELSE 0 END), 0) -
            COALESCE(SUM(CASE WHEN m.tipo IN ('SAIDA', 'PERDA') THEN m.quantidade ELSE 0 END), 0)
            AS saldo_atual
        FROM insumos i
        JOIN categorias c ON c.id = i.categoria_id
        LEFT JOIN fornecedores f ON f.id = i.fornecedor_id
        LEFT JOIN movimentacoes m ON m.insumo_id = i.id
        WHERE i.nome LIKE ?
        GROUP BY i.id
        ORDER BY i.nome
        """,
        (termo,),
    ).fetchall()

    resultado = []
    for linha in linhas:
        item = dict(linha)
        item["perecivel"] = bool(item["perecivel"])
        item["saldo_atual"] = round(float(item["saldo_atual"]), 4)
        item["abaixo_do_minimo"] = item["saldo_atual"] <= item["estoque_minimo"]
        resultado.append(item)
    return resultado


def atualizar_insumo(
    insumo_id,
    nome,
    unidade,
    categoria_id,
    estoque_minimo,
    perecivel,
    fornecedor_id=None,
):
    nome_limpo = (nome or "").strip()
    unidade_limpa = (unidade or "").strip()
    if not nome_limpo or not unidade_limpa:
        raise ErroRegraNegocio("Nome e unidade de medida são obrigatórios.")
    minimo = _converter_numero(estoque_minimo, "estoque mínimo")
    if minimo < 0:
        raise ErroRegraNegocio("O estoque mínimo não pode ser negativo (RN03).")

    fornecedor_val = int(fornecedor_id) if fornecedor_id else None
    db = get_db()
    cursor = db.execute(
        """
        UPDATE insumos
        SET nome = ?, unidade = ?, estoque_minimo = ?, perecivel = ?, categoria_id = ?, fornecedor_id = ?
        WHERE id = ?
        """,
        (
            nome_limpo,
            unidade_limpa,
            minimo,
            1 if perecivel else 0,
            int(categoria_id),
            fornecedor_val,
            insumo_id,
        ),
    )
    if cursor.rowcount == 0:
        raise ErroRegraNegocio("Insumo não encontrado.")
    db.commit()


def excluir_insumo(insumo_id):
    db = get_db()
    total_movs = db.execute(
        "SELECT COUNT(*) AS total FROM movimentacoes WHERE insumo_id = ?",
        (insumo_id,),
    ).fetchone()["total"]
    if total_movs > 0:
        logger.warning(
            "RN02 bloqueou exclusão do insumo id=%s: já possui %s movimentação(ões)",
            insumo_id,
            total_movs,
        )
        raise ErroRegraNegocio(
            "Não é possível excluir um insumo que já possui movimentações registradas (RN02)."
        )
    db.execute("DELETE FROM lotes WHERE insumo_id = ?", (insumo_id,))
    db.execute("DELETE FROM insumos WHERE id = ?", (insumo_id,))
    db.commit()


def _descontar_dos_lotes(db, insumo_id, quantidade):
    restante = round(float(quantidade), 4)
    lotes = db.execute(
        """
        SELECT id, quantidade_atual
        FROM lotes
        WHERE insumo_id = ? AND quantidade_atual > 0
        ORDER BY CASE WHEN data_validade IS NULL THEN 1 ELSE 0 END, data_validade ASC, id ASC
        """,
        (insumo_id,),
    ).fetchall()

    for lote in lotes:
        if restante <= 0:
            break
        disponivel = float(lote["quantidade_atual"])
        desconto = min(disponivel, restante)
        novo_saldo_lote = round(disponivel - desconto, 4)
        db.execute(
            "UPDATE lotes SET quantidade_atual = ? WHERE id = ?",
            (novo_saldo_lote, lote["id"]),
        )
        restante = round(restante - desconto, 4)


def registrar_entrada(
    insumo_id, quantidade, data_validade=None, motivo="", data_referencia=None
):
    insumo = obter_insumo(insumo_id)
    if insumo is None:
        raise ErroRegraNegocio("Selecione um insumo válido.")

    qtd = _converter_numero(quantidade, "quantidade")
    if qtd <= 0:
        logger.warning(
            "RN02 bloqueou entrada em '%s': quantidade=%s", insumo["nome"], qtd
        )
        raise ErroRegraNegocio("A quantidade de entrada deve ser maior que zero (RN02).")

    hoje = _converter_data(data_referencia) or date.today()
    validade_obj = _converter_data(data_validade)

    if insumo["perecivel"]:
        if validade_obj is None:
            logger.warning(
                "RN04 bloqueou entrada em '%s': perecível sem data de validade",
                insumo["nome"],
            )
            raise ErroRegraNegocio(
                f"O insumo '{insumo['nome']}' é perecível e exige data de validade (RN04)."
            )
        if validade_obj < hoje:
            logger.warning(
                "RN04 bloqueou entrada em '%s': validade vencida (%s < %s)",
                insumo["nome"],
                validade_obj,
                hoje,
            )
            raise ErroRegraNegocio(
                "Não é permitido registrar entrada com data de validade já vencida (RN04)."
            )

    validade_str = validade_obj.isoformat() if validade_obj else None
    motivo_limpo = (motivo or "").strip()

    db = get_db()
    cursor = db.execute(
        """
        INSERT INTO movimentacoes (insumo_id, tipo, quantidade, data_validade, motivo)
        VALUES (?, 'ENTRADA', ?, ?, ?)
        """,
        (insumo_id, qtd, validade_str, motivo_limpo),
    )
    db.execute(
        """
        INSERT INTO lotes (insumo_id, quantidade_inicial, quantidade_atual, data_validade)
        VALUES (?, ?, ?, ?)
        """,
        (insumo_id, qtd, qtd, validade_str),
    )
    db.commit()
    logger.info(
        "ENTRADA registrada: insumo='%s', qtd=%s %s, validade=%s",
        insumo["nome"],
        qtd,
        insumo["unidade"],
        validade_str or "N/A",
    )
    return cursor.lastrowid


def registrar_saida(insumo_id, quantidade, motivo=""):
    insumo = obter_insumo(insumo_id)
    if insumo is None:
        raise ErroRegraNegocio("Selecione um insumo válido.")

    qtd = _converter_numero(quantidade, "quantidade")
    if qtd <= 0:
        logger.warning(
            "RN02 bloqueou saída em '%s': quantidade=%s", insumo["nome"], qtd
        )
        raise ErroRegraNegocio("A quantidade de saída deve ser maior que zero (RN02).")

    saldo = insumo["saldo_atual"]
    if qtd > saldo:
        logger.warning(
            "RN01 bloqueou saída em '%s': tentativa=%s %s, saldo=%s %s",
            insumo["nome"],
            qtd,
            insumo["unidade"],
            saldo,
            insumo["unidade"],
        )
        raise ErroRegraNegocio(
            f"Saldo insuficiente: restam {saldo:g} {insumo['unidade']}"
        )

    db = get_db()
    _descontar_dos_lotes(db, insumo_id, qtd)
    cursor = db.execute(
        """
        INSERT INTO movimentacoes (insumo_id, tipo, quantidade, motivo)
        VALUES (?, 'SAIDA', ?, ?)
        """,
        (insumo_id, qtd, (motivo or "").strip()),
    )
    db.commit()
    logger.info(
        "SAIDA registrada: insumo='%s', qtd=%s %s",
        insumo["nome"],
        qtd,
        insumo["unidade"],
    )
    return cursor.lastrowid


def registrar_perda(insumo_id, quantidade, motivo=""):
    insumo = obter_insumo(insumo_id)
    if insumo is None:
        raise ErroRegraNegocio("Selecione um insumo válido.")

    motivo_limpo = (motivo or "").strip()
    if not motivo_limpo:
        logger.warning(
            "RN06 bloqueou perda em '%s': motivo vazio", insumo["nome"]
        )
        raise ErroRegraNegocio(
            "Informe o motivo da perda (ex.: vencimento, queda, queima na chapa) (RN06)."
        )

    qtd = _converter_numero(quantidade, "quantidade")
    if qtd <= 0:
        raise ErroRegraNegocio("A quantidade da perda deve ser maior que zero (RN02).")

    saldo = insumo["saldo_atual"]
    if qtd > saldo:
        logger.warning(
            "RN01 bloqueou perda em '%s': tentativa=%s %s, saldo=%s %s",
            insumo["nome"],
            qtd,
            insumo["unidade"],
            saldo,
            insumo["unidade"],
        )
        raise ErroRegraNegocio(
            f"Saldo insuficiente: restam {saldo:g} {insumo['unidade']}"
        )

    db = get_db()
    _descontar_dos_lotes(db, insumo_id, qtd)
    cursor = db.execute(
        """
        INSERT INTO movimentacoes (insumo_id, tipo, quantidade, motivo)
        VALUES (?, 'PERDA', ?, ?)
        """,
        (insumo_id, qtd, motivo_limpo),
    )
    db.commit()
    logger.info(
        "PERDA registrada: insumo='%s', qtd=%s %s, motivo='%s'",
        insumo["nome"],
        qtd,
        insumo["unidade"],
        motivo_limpo,
    )
    return cursor.lastrowid


def listar_lotes_ativos(insumo_id=None):
    db = get_db()
    if insumo_id is not None:
        linhas = db.execute(
            """
            SELECT l.*, i.nome AS insumo_nome, i.unidade
            FROM lotes l
            JOIN insumos i ON i.id = l.insumo_id
            WHERE l.insumo_id = ? AND l.quantidade_atual > 0
            ORDER BY CASE WHEN l.data_validade IS NULL THEN 1 ELSE 0 END, l.data_validade ASC, l.id ASC
            """,
            (insumo_id,),
        ).fetchall()
    else:
        linhas = db.execute(
            """
            SELECT l.*, i.nome AS insumo_nome, i.unidade
            FROM lotes l
            JOIN insumos i ON i.id = l.insumo_id
            WHERE l.quantidade_atual > 0
            ORDER BY CASE WHEN l.data_validade IS NULL THEN 1 ELSE 0 END, l.data_validade ASC, l.id ASC
            """
        ).fetchall()
    return [dict(linha) for linha in linhas]


def listar_alertas_estoque_minimo():
    return [item for item in listar_insumos() if item["abaixo_do_minimo"]]


def listar_alertas_validade(data_referencia=None, dias_aviso=3):
    hoje = _converter_data(data_referencia) or date.today()
    limite = hoje + timedelta(days=dias_aviso)
    db = get_db()
    linhas = db.execute(
        """
        SELECT l.*, i.nome AS insumo_nome, i.unidade
        FROM lotes l
        JOIN insumos i ON i.id = l.insumo_id
        WHERE l.quantidade_atual > 0 AND l.data_validade IS NOT NULL
        ORDER BY l.data_validade ASC, l.id ASC
        """
    ).fetchall()

    vencidos = []
    vence_em_breve = []
    for linha in linhas:
        lote = dict(linha)
        validade_lote = date.fromisoformat(lote["data_validade"])
        dias_restantes = (validade_lote - hoje).days
        lote["dias_restantes"] = dias_restantes
        if validade_lote < hoje:
            vencidos.append(lote)
        elif validade_lote <= limite:
            vence_em_breve.append(lote)

    return {"vencidos": vencidos, "vence_em_breve": vence_em_breve}


def listar_movimentacoes(insumo_id=None, tipo=""):
    db = get_db()
    filtros = []
    parametros = []
    if insumo_id:
        filtros.append("m.insumo_id = ?")
        parametros.append(int(insumo_id))
    if tipo in ("ENTRADA", "SAIDA", "PERDA"):
        filtros.append("m.tipo = ?")
        parametros.append(tipo)

    clausula_where = f"WHERE {' AND '.join(filtros)}" if filtros else ""
    linhas = db.execute(
        f"""
        SELECT m.*, i.nome AS insumo_nome, i.unidade
        FROM movimentacoes m
        JOIN insumos i ON i.id = m.insumo_id
        {clausula_where}
        ORDER BY m.id DESC
        """,
        parametros,
    ).fetchall()
    return [dict(linha) for linha in linhas]


def popular_dados_exemplo():
    if listar_insumos():
        return False

    hoje = date.today()
    cat_paes = criar_categoria("Pães e Massas")
    cat_carnes = criar_categoria("Carnes")
    cat_frios = criar_categoria("Frios e Laticínios")
    cat_horti = criar_categoria("Hortifrúti")
    cat_emb = criar_categoria("Embalagens")

    forn_padaria = criar_fornecedor("Padaria Pão Quente", "(44) 3224-1020")
    forn_atacado = criar_fornecedor("Atacadista Bom Preço", "(44) 3025-8899")

    pao = criar_insumo("Pão de Hambúrguer", "un", cat_paes, 30, True, forn_padaria)
    carne = criar_insumo("Hambúrguer Bovino 150g", "un", cat_carnes, 25, True, forn_atacado)
    queijo = criar_insumo("Queijo Mussarela Fatiado", "kg", cat_frios, 3, True, forn_atacado)
    tomate = criar_insumo("Tomate Saladete", "kg", cat_horti, 4, True, forn_atacado)
    embalagem = criar_insumo("Caixa Térmica Lanche", "un", cat_emb, 50, False, forn_atacado)

    registrar_entrada(pao, 60, hoje + timedelta(days=2), "Entrega da manhã", hoje)
    registrar_saida(pao, 35, "Movimento de sexta")

    registrar_entrada(carne, 50, hoje + timedelta(days=12), "Reposição freezer", hoje)
    registrar_saida(carne, 15, "Uso na chapa")

    registrar_entrada(queijo, 4.5, hoje + timedelta(days=1), "Peça fatiada", hoje)
    registrar_perda(queijo, 0.5, "Pontas ressecadas na geladeira")

    registrar_entrada(tomate, 5.0, hoje + timedelta(days=3), "Feira", hoje)
    registrar_saida(tomate, 2.0, "Saladas dos lanches")

    registrar_entrada(embalagem, 120, None, "Pacote fechado", hoje)
    registrar_saida(embalagem, 40, "Pedidos para viagem")
    return True
