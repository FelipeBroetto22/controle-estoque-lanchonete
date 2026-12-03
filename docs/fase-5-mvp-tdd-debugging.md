# Fase 5 — MVP Finalizado, TDD e Guia de Debugging

**Projeto:** Sistema de Controle de Estoque para uma Lanchonete Pequena
**Disciplina:** Gestão de Projetos — Prof. Me. Cassiano Borim
**Aluno:** Felipe Broetto Araujo — RA 23167564-2 (trabalho individual)
**Entrega:** 05/11

---

## 1. Entrega do MVP e Roteiro de Validação

- **Link do MVP online (Render):** https://controle-estoque-lanchonete.onrender.com

O MVP foi implementado em Python com Flask, SQLite e Bootstrap, respeitando todas as 6 Regras de Negócio (RN01 a RN06) levantadas na Fase 2 e as histórias das 3 Sprints planejadas na Fase 4.

> **Nota sobre o plano gratuito do Render:** após 15 minutos sem uso, o servidor gratuito do Render entra em repouso e o disco temporário é reiniciado junto com o arquivo SQLite. Na próxima visita a página inicial pode levar de 30 a 50 segundos para acordar, e basta clicar no botão **"Carregar dados de exemplo da lanchonete"** para preencher o estoque de demonstração novamente.

### Como testar o MVP pelo navegador (local ou pelo link do Render)
1. **Carregar cenário rápido:** na tela inicial (`/`), se o banco estiver vazio, há o botão **"Carregar dados de exemplo da lanchonete"**. Com um clique ele cria categorias, fornecedores, insumos (pão, hambúrguer, queijo, tomate e embalagem) e movimentações reais para visualizar os alertas funcionando na hora.
2. **Testar RN01 (proibição de estoque negativo):** clique em **"- Saída Cozinha"**, escolha um insumo e informe uma quantidade maior do que o saldo mostrado no seletor. O sistema bloqueia a gravação e exibe na tela *"Saldo insuficiente: restam X un"*.
3. **Testar RN04 (validade obrigatória em perecíveis):** clique em **"+ Entrada"**, selecione um insumo perecível (como *Queijo Mussarela*) e tente salvar sem data de validade ou com data de ontem. O sistema recusa a operação.
4. **Testar RN05 (alerta de vencimento e PVPS):** cadastre uma entrada com validade para daqui a 2 dias. Ela aparece imediatamente no card **"Controle de Validade (Regra PVPS)"** da tela inicial para o chapeiro usar primeiro.
5. **Testar RN06 (motivo obrigatório na perda):** clique em **"Registrar Perda"** e tente enviar sem motivo, ou preencha um motivo (ex.: *Queimou na chapa*) para ver o desconto no saldo e o registro em `/historico`.

---

## 2. Desenvolvimento Orientado a Testes (TDD com `pytest`)

Segui o ciclo **Red → Green → Refactor** para construir a camada `app/servicos.py`:

1. **Red (teste falhando primeiro):** escrevi os testes em `tests/test_regras_estoque.py` usando um banco SQLite temporário limpo a cada teste (`tmp_path` no `tests/conftest.py`), cobrindo cálculo de saldo (RN02), bloqueio de saída/perda maior que o saldo (RN01), alerta de mínimo (RN03), exigência de validade em perecíveis (RN04), desconto pelo lote que vence antes (RN05) e motivo de perda (RN06).
2. **Green (código direto para passar):** implementei as funções em `app/servicos.py` disparando `ErroRegraNegocio` quando alguma regra falha.
3. **Refactor (limpeza e integração):** criei `tests/test_rotas.py` simulando o envio dos formulários HTML pelo `test_client()` do Flask e configurei o workflow `.github/workflows/testes.yml` para rodar `pytest -v` automaticamente a cada push ou Pull Request no GitHub.

Para rodar todos os testes localmente:
```powershell
pytest -v
```

---

## 3. Guia Prático de Debugging (Logs e Erros Comuns de Estoque)

Configurei o logger `"estoque"` com a biblioteca nativa `logging` do Python em `app/__init__.py`. Todas as entradas, saídas, perdas e bloqueios de regra saem no terminal (e nos logs do Render) com data, hora, nível (`INFO` ou `WARNING`) e qual RN barrou a ação.

### Exemplo real de saída no log
```text
[2026-12-02 21:35:10] INFO [estoque]: ENTRADA registrada: insumo='Queijo Mussarela', qtd=3.0 kg, validade=2026-12-09
[2026-12-02 21:35:14] WARNING [estoque]: RN01 bloqueou saída em 'Queijo Mussarela': tentativa=5.0 kg, saldo=3.0 kg
[2026-12-02 21:35:22] WARNING [estoque]: RN06 bloqueou perda em 'Pão de Hambúrguer': motivo vazio
```

### Como rastrear e corrigir 3 problemas comuns no estoque

#### Caso 1 — Funcionário reclama que "o sistema não deixou dar baixa" (RN01)
- **Sintoma:** aparece a mensagem vermelha *"Saldo insuficiente: restam X kg"* na tela de saída.
- **Como investigar:** olhe o terminal/log por `WARNING [estoque]: RN01 bloqueou saída` e abra a tela `/historico` filtrando pelo insumo.
- **Causa comum na lanchonete:** a mercadoria chegou cedo (ex.: entrega do pão), foi pra cozinha, mas ninguém lançou a **Entrada** antes do chapeiro tentar lançar a **Saída**. Basta lançar a entrada pendente e repetir a saída.

#### Caso 2 — Lote vencido continua aparecendo no painel mesmo depois de jogar fora
- **Sintoma:** o card de validade na tela inicial continua listando um lote vermelho como *Vencido*.
- **Como investigar:** verifique em `app/servicos.py` na função `_descontar_dos_lotes` se o desconto da perda zerou `quantidade_atual` na tabela `lotes`.
- **Como resolver no uso diário:** no próprio painel inicial, clique no botão **"Dar baixa perda"** ao lado do lote vencido. Ele já preenche o insumo, a quantidade restante daquele lote e o motivo *"Vencimento de lote"*, zerando `quantidade_atual` do lote vencido primeiro (ordem `data_validade ASC`).

#### Caso 3 — Arredondamento de casas decimais em pesagens por quilo (`0.30000000000000004`)
- **Sintoma:** ao somar/subtrair pesos quebrados em `float` (como `4.5 - 0.3 - 0.1`), o Python pode gerar dízimas de ponto flutuante e travar uma saída exata do saldo restante.
- **Como foi prevenido no código:** em `calcular_saldo()` e `_descontar_dos_lotes()` apliquei `round(..., 4)` em todas as somas e subtrações, além do filtro `qtd` no Jinja2 para exibir valores limpos nas telas.

---

## 4. Passo a Passo para Publicar no Render

O repositório já possui o `requirements.txt` (com `gunicorn`), o `run.py` e o `render.yaml`:

1. Suba o código atualizado para o GitHub.
2. Acesse https://dashboard.render.com/, clique em **New +** → **Web Service** e conecte o repositório `FelipeBroetto22/controle-estoque-lanchonete`.
3. Configure os campos:
   - **Branch:** `main` (após o merge final da `develop` na `main`)
   - **Runtime:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn run:app`
   - **Instance Type:** `Free`
4. O serviço já foi publicado e validado no endereço oficial: https://controle-estoque-lanchonete.onrender.com (incluído no `README.md` para acesso direto).

---

## 5. Referências usadas nesta fase

- **Slides da disciplina:** *Atividade Prática — Da ideia ao projeto final* (slide 10: Etapa 5 — MVP finalizado pronto para testes e validação).
- **Fontes externas:** documentação oficial de fixtures do `pytest`, guia oficial de `logging` do Python e guia de deploy Flask com Gunicorn no Render (links completos em [fontes.md](fontes.md)).
