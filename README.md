# Controle de Estoque para Lanchonete

Projeto da disciplina de Gestão de Projetos (Unicesumar, Prof. Cassiano Ricardo Ferreira Borim Da Silva).
Sistema web para controlar o estoque de uma lanchonete pequena: cadastro de insumos, categorias e fornecedores, movimentações de entrada, saída e perda, alerta de estoque mínimo e controle de validade de perecíveis (PVPS).

**Aluno:** Felipe Broetto Araujo — RA 23167564-2

- **Link do MVP online (Render):** https://controle-estoque-lanchonete.onrender.com

*(Observação: no plano gratuito do Render o servidor entra em repouso após 15 minutos sem acesso; ao abrir depois de um tempo, a primeira tela pode levar cerca de 30 a 50 segundos para carregar e o SQLite volta zerado — basta clicar em **"Carregar dados de exemplo da lanchonete"** na tela inicial para validar na hora.)*

## Tecnologias

- **Backend:** Python 3.12 + Flask
- **Banco de dados:** SQLite (`sqlite3` nativo, com criação automática das tabelas ao iniciar)
- **Interface:** HTML5, Jinja2 e Bootstrap 5 (responsivo para celular e computador)
- **Testes e Qualidade:** `pytest` (TDD para as regras RN01 a RN06), logs com `logging` e integração contínua via GitHub Actions

## Documentação do Projeto

Todos os entregáveis acadêmicos e técnicos estão na pasta `docs/`:

1. [Fase 1 — Descoberta](docs/fase-1-descoberta.md) (problemas, solução desejada/planejada, Visão do Produto e classificação por motivação)
2. [Fase 2 — Regras de Negócio, Partes Interessadas e Matriz RACI](docs/fase-2-regras-partes-interessadas.md) (RN01 a RN06, PI01 a PI06 e RACI)
3. [Fase 3 — Escopo e Backlog Completos](docs/fase-3-escopo-backlog.md) (RF, RNF e Product Backlog priorizado com MoSCoW)
4. [Fase 4 — Backlog do MVP via SCRUM](docs/fase-4-backlog-mvp-sprints.md) (recorte do MVP, 3 Sprints com margem de cronograma, Histórias de Usuário, INVEST e DoD)
5. [SDD — Arquitetura e Diagramas](docs/sdd-arquitetura-diagramas.md) (arquitetura em camadas, DER, Casos de Uso, Classes e Sequência)
6. [Fase 5 — MVP Finalizado, TDD e Guia de Debugging](docs/fase-5-mvp-tdd-debugging.md) (roteiro de validação, testes, logs e deploy no Render)
7. [Fontes e Referências](docs/fontes.md) (slides da disciplina e referências técnicas consultadas)

## Como rodar localmente

No PowerShell, dentro da pasta do projeto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run.py
```

Depois abra `http://127.0.0.1:5000` no navegador. Na tela inicial há um botão para carregar dados de exemplo da lanchonete em um clique.

## Como rodar os testes automatizados

```powershell
pytest -v
```

## Fluxo de trabalho no GitHub (SDLC)

- `main`: versão final validada (conectada ao deploy no Render).
- `develop`: branch de integração das entregas.
- `feature/...`: uma branch por fase/funcionalidade, integrada via Pull Request usando o template em `.github/pull_request_template.md`.
- `.github/workflows/testes.yml`: executa o `pytest` automaticamente em cada push e Pull Request.
- Commits no padrão Conventional Commits (`docs:`, `feat:`, `fix:`, `test:`, `chore:`).
