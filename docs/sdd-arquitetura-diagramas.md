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

Os diagramas abaixo estão em **Mermaid** (que já renderiza direto no GitHub e na pré-visualização da IDE) e também podem ser importados no **draw.io** (*Arrange → Insert → Advanced → Mermaid*). No Diagrama de Casos de Uso deixei também a versão em **PlantUML**, caso prefira colar em ferramentas compatíveis com UML tradicional.

### 5.1. Diagrama de Casos de Uso

Mostra o que cada ator principal da lanchonete (Dono, Atendente e Chapeiro) faz no sistema.

```mermaid
flowchart LR
    Dono(["Dono da Lanchonete"])
    Atendente(["Atendente de Balcão"])
    Chapeiro(["Chapeiro / Cozinha"])

    subgraph Sistema["Sistema de Controle de Estoque da Lanchonete"]
        UC01(["Gerenciar Categorias e Fornecedores"])
        UC02(["Cadastrar Insumos e Estoque Mínimo"])
        UC03(["Registrar Entrada de Insumo e Validade"])
        UC04(["Registrar Saída para Uso na Cozinha"])
        UC05(["Registrar Perda / Descarte com Motivo"])
        UC06(["Consultar Painel de Alertas (Mínimo e Validade)"])
        UC07(["Consultar Saldo Atual e Histórico"])
    end

    Dono --> UC01
    Dono --> UC02
    Dono --> UC06
    Dono --> UC07

    Atendente --> UC03
    Atendente --> UC06
    Atendente --> UC07

    Chapeiro --> UC04
    Chapeiro --> UC05
    Chapeiro --> UC06
```

<details>
<summary>Código equivalente em PlantUML (para Astah / PlantUML)</summary>

```plantuml
@startuml
left to right direction
actor "Dono da Lanchonete" as Dono
actor "Atendente de Balcão" as Atendente
actor "Chapeiro / Cozinha" as Chapeiro

rectangle "Sistema de Controle de Estoque da Lanchonete" {
  usecase "Gerenciar Categorias e Fornecedores" as UC01
  usecase "Cadastrar Insumos e Estoque Mínimo" as UC02
  usecase "Registrar Entrada de Insumo e Validade" as UC03
  usecase "Registrar Saída para Uso na Cozinha" as UC04
  usecase "Registrar Perda / Descarte com Motivo" as UC05
  usecase "Consultar Painel de Alertas (Mínimo e Validade)" as UC06
  usecase "Consultar Saldo Atual e Histórico" as UC07
}

Dono --> UC01
Dono --> UC02
Dono --> UC06
Dono --> UC07

Atendente --> UC03
Atendente --> UC06
Atendente --> UC07

Chapeiro --> UC04
Chapeiro --> UC05
Chapeiro --> UC06
@enduml
```
</details>

---

### 5.2. Diagrama de Entidade-Relacionamento (DER)

Representa as 5 tabelas do banco SQLite e suas chaves primárias (`PK`) e estrangeiras (`FK`).

```mermaid
erDiagram
    CATEGORIAS ||--o{ INSUMOS : "classifica"
    FORNECEDORES ||--o{ INSUMOS : "fornece"
    INSUMOS ||--o{ LOTES : "possui"
    INSUMOS ||--o{ MOVIMENTACOES : "registra"

    CATEGORIAS {
        int id PK
        string nome UK
    }

    FORNECEDORES {
        int id PK
        string nome
        string telefone
    }

    INSUMOS {
        int id PK
        string nome
        string unidade
        float estoque_minimo
        int perecivel
        int categoria_id FK
        int fornecedor_id FK
    }

    LOTES {
        int id PK
        int insumo_id FK
        float quantidade_inicial
        float quantidade_atual
        date data_validade
        datetime criado_em
    }

    MOVIMENTACOES {
        int id PK
        int insumo_id FK
        string tipo
        float quantidade
        date data_validade
        string motivo
        datetime criado_em
    }
```

---

### 5.3. Diagrama de Classes (Domínio de Estoque)

Segue a notação UML vista na aula de *Engenharia de Software — Diagrama de Classes* (Guedes, 2007): atributos privados (`-`), métodos públicos (`+`), multiplicidades (`1`, `0..*`), agregação (`o--`) entre `Categoria`/`Fornecedor` e `Insumo` (podem existir de forma independente) e composição (`*--`) entre `Insumo` e `Lote`/`Movimentacao` (não existem sem o insumo).

```mermaid
classDiagram
    class Categoria {
        -int id
        -String nome
        +cadastrar() void
        +listar() List~Categoria~
    }

    class Fornecedor {
        -int id
        -String nome
        -String telefone
        +cadastrar() void
        +listar() List~Fornecedor~
    }

    class Insumo {
        -int id
        -String nome
        -String unidade
        -float estoqueMinimo
        -bool perecivel
        +calcularSaldoAtual() float
        +estaAbaixoDoMinimo() bool
    }

    class Lote {
        -int id
        -float quantidadeInicial
        -float quantidadeAtual
        -Date dataValidade
        +estaVencido(Date dataRef) bool
        +venceEmBreve(Date dataRef, int dias) bool
        +descontarQuantidade(float qtd) float
    }

    class Movimentacao {
        -int id
        -String tipo
        -float quantidade
        -Date dataValidade
        -String motivo
        -DateTime criadoEm
        +validar() void
    }

    class EstoqueService {
        +registrarEntrada(int insumoId, float qtd, Date validade, String motivo) void
        +registrarSaida(int insumoId, float qtd, String motivo) void
        +registrarPerda(int insumoId, float qtd, String motivo) void
        +listarAlertasEstoqueMinimo() List~Insumo~
        +listarAlertasValidade(Date dataRef) Map
    }

    Categoria "1" o-- "0..*" Insumo : classifica
    Fornecedor "0..1" o-- "0..*" Insumo : fornece
    Insumo "1" *-- "0..*" Lote : controla validade
    Insumo "1" *-- "0..*" Movimentacao : possui historico
    EstoqueService ..> Insumo : aplica RN01 a RN06
    EstoqueService ..> Lote : baixa PVPS
    EstoqueService ..> Movimentacao : grava
```

---

### 5.4. Diagrama de Sequência (Entrada e Saída de Estoque)

Mostra o passo a passo das duas operações mais importantes do sistema: uma **Entrada** de perecível (validando RN02 e RN04) e uma **Saída** na cozinha (validando RN01 e descontando do lote que vence primeiro pela RN05).

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Atendente / Chapeiro
    participant Rota as Rotas Flask (rotas.py)
    participant Servico as Serviço de Estoque (servicos.py)
    participant Banco as Banco SQLite (banco.py)

    Note over Usuario,Banco: Fluxo 1 — Entrada de Insumo Perecível (RN02 e RN04)
    Usuario->>Rota: POST /movimentacoes/entrada (insumo_id, qtd, data_validade)
    Rota->>Servico: registrar_entrada(insumo_id, qtd, data_validade)
    Servico->>Banco: Busca dados do insumo (perecivel?)
    Banco-->>Servico: Retorna insumo
    alt Quantidade <= 0 ou Perecível sem validade / validade vencida
        Servico-->>Rota: Lança ErroRegraNegocio e grava warning no log
        Rota-->>Usuario: Exibe mensagem de erro na tela
    else Dados válidos
        Servico->>Banco: INSERT em movimentacoes (tipo='ENTRADA')
        Servico->>Banco: INSERT em lotes (quantidade_atual=qtd, data_validade)
        Banco-->>Servico: Commit concluído
        Servico-->>Rota: Sucesso (grava info no log)
        Rota-->>Usuario: Redireciona com aviso de entrada registrada
    end

    Note over Usuario,Banco: Fluxo 2 — Saída para Uso na Cozinha (RN01, RN02 e RN05)
    Usuario->>Rota: POST /movimentacoes/saida (insumo_id, qtd)
    Rota->>Servico: registrar_saida(insumo_id, qtd)
    Servico->>Banco: Calcula saldo atual e busca lotes ativos ordenados por data_validade ASC
    Banco-->>Servico: Saldo disponível e lista de lotes
    alt qtd > saldo_atual (RN01 — Proibição de saldo negativo)
        Servico-->>Rota: Lança ErroRegraNegocio ("Saldo insuficiente") e grava log
        Rota-->>Usuario: Exibe bloqueio na tela sem alterar o banco
    else Saldo suficiente
        Servico->>Banco: Desconta qtd dos lotes começando pelo que vence primeiro (PVPS - RN05)
        Servico->>Banco: INSERT em movimentacoes (tipo='SAIDA')
        Banco-->>Servico: Commit concluído
        Servico-->>Rota: Sucesso (grava info no log)
        Rota-->>Usuario: Redireciona com saldo atualizado
    end
```

---

## 6. Referências usadas nesta etapa

- **Slides da disciplina:** *Engenharia de Software — Conceitos básicos de orientação a objetos e Diagrama de classes* (slides 1 a 27: visibilidade, multiplicidade, associação, agregação e composição segundo Guedes, 2007) e *Atividade Prática* (slide 3: ferramentas CASE para os diagramas).
- **Fonte externa:** documentação oficial do Flask sobre padrão de conexão com SQLite (`sqlite3`) e estrutura em pacotes (detalhado em [fontes.md](fontes.md)).
