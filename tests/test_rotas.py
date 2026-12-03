from datetime import date, timedelta


def test_fluxo_completo_pelas_rotas_web(client):
    resp_inicio = client.get("/")
    assert resp_inicio.status_code == 200

    resp_cat = client.post(
        "/categorias", data={"nome": "Carnes"}, follow_redirects=True
    )
    assert resp_cat.status_code == 200
    assert "Carnes" in resp_cat.get_data(as_text=True)

    resp_forn = client.post(
        "/fornecedores",
        data={"nome": "Açougue Central", "telefone": "(44) 3222-1111"},
        follow_redirects=True,
    )
    assert resp_forn.status_code == 200
    assert "Açougue Central" in resp_forn.get_data(as_text=True)

    resp_insumo = client.post(
        "/insumos",
        data={
            "nome": "Hambúrguer Bovino 150g",
            "unidade": "un",
            "categoria_id": "1",
            "fornecedor_id": "1",
            "estoque_minimo": "10",
            "perecivel": "1",
        },
        follow_redirects=True,
    )
    assert resp_insumo.status_code == 200
    assert "Hambúrguer Bovino 150g" in resp_insumo.get_data(as_text=True)

    validade = (date.today() + timedelta(days=2)).isoformat()
    resp_entrada = client.post(
        "/movimentacoes/entrada",
        data={
            "insumo_id": "1",
            "quantidade": "8",
            "data_validade": validade,
            "motivo": "Compra semanal",
        },
        follow_redirects=True,
    )
    assert resp_entrada.status_code == 200

    resp_saida_erro = client.post(
        "/movimentacoes/saida",
        data={"insumo_id": "1", "quantidade": "20", "motivo": "Sábado à noite"},
        follow_redirects=True,
    )
    texto_erro = resp_saida_erro.get_data(as_text=True)
    assert "Saldo insuficiente" in texto_erro

    resp_perda = client.post(
        "/movimentacoes/perda",
        data={"insumo_id": "1", "quantidade": "2", "motivo": "Queimou na chapa"},
        follow_redirects=True,
    )
    assert resp_perda.status_code == 200

    painel = client.get("/").get_data(as_text=True)
    assert "Hambúrguer Bovino 150g" in painel

    historico = client.get("/historico").get_data(as_text=True)
    assert "Queimou na chapa" in historico
    assert "Compra semanal" in historico


def test_botao_popular_dados_exemplo_e_edicao(client):
    resp_seed = client.post("/popular-exemplo", follow_redirects=True)
    assert resp_seed.status_code == 200
    texto = resp_seed.get_data(as_text=True)
    assert "Pão de Hambúrguer" in texto or "Dados de exemplo" in texto

    resp_edicao = client.post(
        "/categorias/1/editar",
        data={"nome": "Pães Artesanais"},
        follow_redirects=True,
    )
    assert resp_edicao.status_code == 200
    assert "Pães Artesanais" in resp_edicao.get_data(as_text=True)

