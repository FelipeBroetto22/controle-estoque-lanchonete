# SDD (Software Design Document) e Diagramas do Sistema

**Projeto:** Sistema de Controle de Estoque para uma Lanchonete Pequena
**Disciplina:** Gestão de Projetos — Prof. Me. Cassiano Borim
**Aluno:** Felipe Broetto Araujo — RA 23167564-2 (trabalho individual)
**Entrega:** 05/11

Este documento descreve como organizei a arquitetura do código em Python, as tabelas do banco de dados SQLite, as rotas do Flask e os quatro diagramas principais do sistema.

---

## 1. Arquitetura do Sistema

Escolhi uma divisão simples em três camadas dentro do projeto Flask. Evitei criar classes ou padrões complicados demais porque o sistema é pequeno, mas separei as regras de negócio das telas para conseguir testar tudo com `pytest` sem depender do navegador:

1. **Rotas e Telas (`app/rotas.py` e `app/templates/`):** recebem os dados dos formulários HTML (estilizados com Bootstrap 5), chamam as funções da camada de serviço e mostram mensagens de aviso ou erro para o usuário com o `flash` do Flask.
2. **Serviços e Regras de Negócio (`app/servicos.py`):** concentram toda a lógica das 6 Regras de Negócio (RN01 a RN06), os cálculos de saldo, a baixa por validade (PVPS) e os registros de log com a biblioteca `logging`. Quando uma regra é violada (por exemplo, saída maior que o saldo), o serviço lança um `ErroRegraNegocio` com uma mensagem clara em português.
3. **Banco de Dados (`app/banco.py` e `app/schema.sql`):** abre e fecha a conexão com o arquivo SQLite a cada requisição usando o objeto `g` do Flask (padrão oficial da documentação do Flask) e cria as tabelas automaticamente quando o sistema sobe.

```mermaid
flowchart LR
    U["Usuário no Navegador (Dono / Chapeiro / Atendente)"] --> R["Camada de Rotas e Templates (rotas.py + Jinja2)"]
    R --> S["Camada de Serviço e Regras RN01-RN06 (servicos.py)"]
    S --> B["Camada de Dados (banco.py + SQLite)"]
    T["Testes Automatizados (pytest)"] --> S
    T --> R
```

---

## 2. Estrutura de Pastas

```text
controle-estoque-lanchonete/
├── .github/
│   ├── pull_request_template.md
│   └── workflows/
│       └── testes.yml              # Roda o pytest a cada push e Pull Request
├── app/
│   ├── __init__.py                 # Função create_app() (Application Factory)
│   ├── banco.py                    # Conexão com o SQLite e criação das tabelas
│   ├── schema.sql                  # Script SQL das tabelas do banco
│   ├── servicos.py                 # Regras de negócio (RN01 a RN06) e logs
│   ├── rotas.py                    # Endpoints web do Flask
│   └── templates/                  # Telas HTML com Jinja2 e Bootstrap
│       ├── base.html
│       ├── index.html              # Painel inicial com alertas
│       ├── categorias.html
│       ├── fornecedores.html
│       ├── insumos.html
│       ├── movimentacao_form.html  # Formulário de entrada, saída e perda
│       └── historico.html
├── docs/                           # Documentação acadêmica das 5 fases e SDD
├── tests/
│   ├── conftest.py                 # Banco SQLite temporário para os testes
│   ├── test_regras_estoque.py      # Testes unitários das RN01 a RN06 (TDD)
│   └── test_rotas.py               # Testes de integração das telas e formulários
├── .gitignore
├── README.md
├── requirements.txt
└── run.py                          # Arquivo para iniciar o servidor
```

---

## 3. Modelagem do Banco de Dados (SQLite)

Para atender todas as regras da Fase 2 sem complicar as consultas, criei 5 tabelas:

- **`categorias`**: guarda os grupos de insumos (Carnes, Frios, Hortifrúti, Pães, Bebidas, Embalagens).
- **`fornecedores`**: guarda nome e telefone de contato de quem vende para a lanchonete.
- **`insumos`**: guarda o cadastro do item, a unidade (`kg`, `un`, `L`, `pct`), o `estoque_minimo` (RN03) e o campo booleano `perecivel` (`0` ou `1`, para a RN04).
- **`lotes`**: cada entrada de insumo gera um lote com `quantidade_inicial`, `quantidade_atual` e `data_validade`. Criei essa tabela separada porque uma lanchonete pode ter na geladeira dois pacotes de queijo comprados em dias diferentes com validades diferentes; assim o sistema sabe descontar primeiro do lote que vence antes (RN05 — PVPS) e só avisa vencimento de lotes que ainda têm saldo (`quantidade_atual > 0`).
- **`movimentacoes`**: guarda todo o histórico de `ENTRADA`, `SAIDA` e `PERDA` com data/hora, quantidade, validade informada e motivo (obrigatório quando `tipo = 'PERDA'`, conforme RN06).

---

## 4. Endpoints (Rotas do Flask)

| Método | Rota | Descrição | RNs aplicadas |
|---|---|---|---|
| `GET` | `/` | Tela inicial com contadores gerais, lista de insumos em alerta de estoque mínimo e lista de lotes vencendo em até 3 dias ou já vencidos | RN03, RN05 |
| `GET, POST` | `/categorias` | Lista as categorias e cadastra uma nova | — |
| `POST` | `/categorias/<id>/excluir` | Exclui uma categoria se não houver insumo vinculado | — |
| `GET, POST` | `/fornecedores` | Lista os fornecedores e cadastra um novo | — |
| `POST` | `/fornecedores/<id>/excluir` | Exclui um fornecedor se não houver insumo vinculado | — |
| `GET, POST` | `/insumos` | Lista os insumos com o saldo calculado, permite buscar por nome e cadastrar novo insumo (saldo inicial sempre 0) | RN02, RN03, RN04 |
| `POST` | `/insumos/<id>/excluir` | Exclui um insumo caso ainda não tenha movimentações registradas | RN02 |
| `GET, POST` | `/movimentacoes/entrada` | Registra entrada de compra, exigindo data de validade não vencida se o insumo for perecível, e cria o lote correspondente | RN02, RN04 |
| `GET, POST` | `/movimentacoes/saida` | Registra saída para uso na cozinha, bloqueando saldo insuficiente e descontando primeiro do lote com validade mais próxima | RN01, RN02, RN05 |
| `GET, POST` | `/movimentacoes/perda` | Registra perda/descarte exigindo motivo obrigatório e bloqueando quantidade maior que o saldo | RN01, RN02, RN06 |
| `GET` | `/historico` | Exibe o histórico de todas as movimentações da mais recente para a mais antiga, com filtro opcional por tipo ou insumo | RN02 |

---

## 5. Diagramas Essenciais

Fiz os quatro diagramas em **PlantUML**. As imagens ficam na pasta `docs/diagramas/` em PNG (para colar no documento ou nos slides) e em SVG (não perde qualidade com zoom). O código-fonte de cada um está no arquivo `.puml` com o mesmo nome, e dá para abrir no Astah, no draw.io (*Arrange → Insert → Advanced → PlantUML*) ou no site plantuml.com.

### 5.1. Diagrama de Casos de Uso

Mostra o que cada ator da lanchonete faz no sistema. As validações das regras de negócio aparecem como `<<include>>`, porque elas sempre rodam junto com a entrada, a saída ou a perda.

![Diagrama de Casos de Uso](diagramas/casos-de-uso.png)

Código: [casos-de-uso.puml](diagramas/casos-de-uso.puml)

### 5.2. Diagrama Entidade-Relacionamento (DER)

As 5 tabelas do SQLite com chaves primárias (PK), estrangeiras (FK) e a cardinalidade de cada relacionamento. O fornecedor é opcional no insumo, por isso aparece com `|o`.

![Diagrama Entidade-Relacionamento](diagramas/der.png)

Código: [der.puml](diagramas/der.puml)

### 5.3. Diagrama de Classes

Segue a notação da aula de Diagrama de Classes (Guedes, 2007): atributos privados (`-`), métodos públicos (`+`), multiplicidade, **agregação** (losango vazio) entre Categoria/Fornecedor e Insumo, porque eles existem sozinhos, e **composição** (losango cheio) entre Insumo e Lote/Movimentação, porque esses não existem sem o insumo.

![Diagrama de Classes](diagramas/classes.png)

Código: [classes.puml](diagramas/classes.puml)

### 5.4. Diagrama de Sequência

Os dois fluxos principais: a **entrada** de um perecível (RN02 e RN04) e a **saída** para a cozinha (RN01, RN02 e RN05), incluindo o caminho de erro quando uma regra bloqueia a operação.

![Diagrama de Sequência](diagramas/sequencia.png)

Código: [sequencia.puml](diagramas/sequencia.puml)

---

## 6. Referências usadas nesta etapa

- **Slides da disciplina:** *Engenharia de Software — Conceitos básicos de orientação a objetos e Diagrama de classes* (slides 1 a 27: visibilidade, multiplicidade, associação, agregação e composição segundo Guedes, 2007) e *Atividade Prática* (slide 3: ferramentas CASE para os diagramas).
- **Fonte externa:** documentação oficial do Flask sobre padrão de conexão com SQLite (`sqlite3`) e estrutura em pacotes (detalhado em [fontes.md](fontes.md)).
