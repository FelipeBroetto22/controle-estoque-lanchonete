from datetime import date, timedelta
import pytest
from app import servicos
from app.servicos import ErroRegraNegocio


def criar_base_padrao():
    cat_frios = servicos.criar_categoria("Frios e Laticínios")
    cat_secos = servicos.criar_categoria("Embalagens")
    fornecedor = servicos.criar_fornecedor("Atacadão do Bairro", "(44) 99999-0000")
    queijo_id = servicos.criar_insumo(
        nome="Queijo Mussarela",
        unidade="kg",
        categoria_id=cat_frios,
        estoque_minimo=3.0,
        perecivel=True,
        fornecedor_id=fornecedor,
    )
    embalagem_id = servicos.criar_insumo(
        nome="Saco de Papel Lanche",
        unidade="un",
        categoria_id=cat_secos,
        estoque_minimo=50.0,
        perecivel=False,
        fornecedor_id=fornecedor,
    )
    return queijo_id, embalagem_id, cat_frios, fornecedor


def test_rn02_insumo_inicia_com_saldo_zero_e_calcula_movimentacoes(app):
    _, embalagem_id, _, _ = criar_base_padrao()
    assert servicos.calcular_saldo(embalagem_id) == 0

    servicos.registrar_entrada(embalagem_id, 100)
    servicos.registrar_saida(embalagem_id, 30)
    servicos.registrar_perda(embalagem_id, 5, motivo="Embalagens rasgadas na chuva")

    assert servicos.calcular_saldo(embalagem_id) == 65


def test_rn02_bloqueia_quantidade_zero_ou_negativa(app):
    _, embalagem_id, _, _ = criar_base_padrao()

    with pytest.raises(ErroRegraNegocio):
        servicos.registrar_entrada(embalagem_id, 0)

    with pytest.raises(ErroRegraNegocio):
        servicos.registrar_entrada(embalagem_id, -5)


def test_rn01_bloqueia_saida_maior_que_saldo(app):
    hoje = date(2026, 12, 2)
    queijo_id, _, _, _ = criar_base_padrao()
    servicos.registrar_entrada(
        queijo_id,
        quantidade=3.0,
        data_validade=hoje + timedelta(days=7),
        data_referencia=hoje,
    )

    with pytest.raises(ErroRegraNegocio, match="Saldo insuficiente: restam 3 kg"):
        servicos.registrar_saida(queijo_id, 5.0)

    assert servicos.calcular_saldo(queijo_id) == 3.0


def test_rn01_bloqueia_perda_maior_que_saldo(app):
    _, embalagem_id, _, _ = criar_base_padrao()
    servicos.registrar_entrada(embalagem_id, 10)

    with pytest.raises(ErroRegraNegocio, match="Saldo insuficiente"):
        servicos.registrar_perda(embalagem_id, 12, motivo="Molhou no estoque")

    assert servicos.calcular_saldo(embalagem_id) == 10


def test_rn03_alerta_estoque_minimo(app):
    _, embalagem_id, _, _ = criar_base_padrao()
    servicos.registrar_entrada(embalagem_id, 50)

    alertas = servicos.listar_alertas_estoque_minimo()
    assert any(item["id"] == embalagem_id for item in alertas)

    servicos.registrar_entrada(embalagem_id, 10)
    alertas_apos_compra = servicos.listar_alertas_estoque_minimo()
    assert not any(item["id"] == embalagem_id for item in alertas_apos_compra)


def test_rn03_recusa_estoque_minimo_negativo(app):
    cat = servicos.criar_categoria("Bebidas")
    with pytest.raises(ErroRegraNegocio):
        servicos.criar_insumo(
            nome="Refrigerante Lata",
            unidade="un",
            categoria_id=cat,
            estoque_minimo=-1,
            perecivel=False,
        )


def test_rn04_perecivel_exige_validade_e_recusa_lote_ja_vencido(app):
    hoje = date(2026, 12, 2)
    queijo_id, _, _, _ = criar_base_padrao()

    with pytest.raises(ErroRegraNegocio, match="validade"):
        servicos.registrar_entrada(queijo_id, 4.0, data_validade=None, data_referencia=hoje)

    with pytest.raises(ErroRegraNegocio, match="vencida"):
        servicos.registrar_entrada(
            queijo_id,
            4.0,
            data_validade=hoje - timedelta(days=1),
            data_referencia=hoje,
        )


def test_rn05_desconta_primeiro_do_lote_que_vence_antes_pvps(app):
    hoje = date(2026, 12, 2)
    queijo_id, _, _, _ = criar_base_padrao()

    servicos.registrar_entrada(
        queijo_id, 5.0, data_validade=hoje + timedelta(days=10), data_referencia=hoje
    )
    servicos.registrar_entrada(
        queijo_id, 3.0, data_validade=hoje + timedelta(days=2), data_referencia=hoje
    )

    servicos.registrar_saida(queijo_id, 4.0)

    lotes = servicos.listar_lotes_ativos(queijo_id)
    assert len(lotes) == 1
    assert lotes[0]["data_validade"] == (hoje + timedelta(days=10)).isoformat()
    assert lotes[0]["quantidade_atual"] == 4.0


def test_rn05_lista_alertas_vencendo_em_ate_3_dias_e_vencidos(app):
    dia_compra = date(2026, 12, 1)
    queijo_id, _, _, _ = criar_base_padrao()

    servicos.registrar_entrada(
        queijo_id, 2.0, data_validade=date(2026, 12, 2), data_referencia=dia_compra
    )
    servicos.registrar_entrada(
        queijo_id, 4.0, data_validade=date(2026, 12, 5), data_referencia=dia_compra
    )
    servicos.registrar_entrada(
        queijo_id, 6.0, data_validade=date(2026, 12, 15), data_referencia=dia_compra
    )

    alertas = servicos.listar_alertas_validade(data_referencia=date(2026, 12, 3))
    assert len(alertas["vencidos"]) == 1
    assert alertas["vencidos"][0]["quantidade_atual"] == 2.0

    assert len(alertas["vence_em_breve"]) == 1
    assert alertas["vence_em_breve"][0]["quantidade_atual"] == 4.0


def test_rn06_perda_exige_motivo_obrigatorio(app):
    _, embalagem_id, _, _ = criar_base_padrao()
    servicos.registrar_entrada(embalagem_id, 20)

    with pytest.raises(ErroRegraNegocio, match="motivo"):
        servicos.registrar_perda(embalagem_id, 2, motivo="   ")


def test_protege_exclusao_de_cadastros_com_vinculos(app):
    _, embalagem_id, cat_frios, fornecedor = criar_base_padrao()
    servicos.registrar_entrada(embalagem_id, 10)

    with pytest.raises(ErroRegraNegocio):
        servicos.excluir_categoria(cat_frios)

    with pytest.raises(ErroRegraNegocio):
        servicos.excluir_fornecedor(fornecedor)

    with pytest.raises(ErroRegraNegocio):
        servicos.excluir_insumo(embalagem_id)


def test_logs_registram_bloqueio_de_regra_de_negocio(app, caplog):
    _, embalagem_id, _, _ = criar_base_padrao()
    servicos.registrar_entrada(embalagem_id, 5)

    with caplog.at_level("WARNING", logger="estoque"):
        with pytest.raises(ErroRegraNegocio):
            servicos.registrar_saida(embalagem_id, 10)

    assert "RN01" in caplog.text
    assert "Saco de Papel Lanche" in caplog.text

