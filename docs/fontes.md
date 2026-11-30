# Fontes e Referências do Projeto

**Projeto:** Sistema de Controle de Estoque para uma Lanchonete Pequena (`controle-estoque-lanchonete`)
**Aluno:** Felipe Broetto Araujo — RA 23167564-2
**Disciplina:** Gestão de Projetos — Prof. Me. Cassiano Borim (Unicesumar)

Este arquivo reúne os materiais que consultei em cada etapa do trabalho: os slides da disciplina, pesquisas no Google (órgãos oficiais e guias técnicos) e o link da conversa com IA, seguindo a orientação da Atividade Prática.

---

## 1. Conversa com IA

Utilizei conversa com IA como apoio de estudo, organização da documentação e revisão das regras de negócio e testes, sempre adaptado ao cenário da lanchonete pequena.

- **Link da conversa:** `[inserir link compartilhado da conversa]`

---

## 2. Materiais da Disciplina (Slides do Professor)

Todos os arquivos abaixo foram disponibilizados pelo Prof. Me. Cassiano Borim na disciplina:

1. **Atividade Prática — Da ideia ao projeto final** (11 slides): roteiro das 5 fases, regras de entrega e regra de ouro sobre contexto e regras de negócio.
2. **Gerenciamento de Projetos — PMBOK e Termo de Abertura** (34 slides): conceito de projeto, patrocinador, escopo, entregas, o que o projeto não inclui e critérios de aceitação.
3. **Duplo Diamante e Pesquisa de Mercado** (23 slides): entendimento de contexto, descoberta de problemas e definição da solução.
4. **Matriz CSD** (5 slides): organização de certezas, suposições e dúvidas no início do projeto.
5. **Partes Interessadas / Stakeholder e Matriz de Comunicação** (17 slides): definição pelo PMBOK, classificação (primárias, secundárias e chave), matriz Interesse x Influência e engajamento.
6. **Matriz GUT e Matriz RACI** (4 slides): critérios de priorização de problemas e definição dos papéis Responsável, Aprovador, Consultado e Informado.
7. **Aulas 7 e 8 — Gestão de Requisitos, Backlog e SCRUM** (75 slides): fluxo RN + PI → Requisitos → Escopo → Funcionalidades → Backlog, Visão do Produto, User Stories (3W's, 3C's, INVEST), Critérios de Aceite e cerimônias do Scrum.
8. **Técnica de Priorização — MoSCoW** (8 slides): separação do backlog em *Must Have*, *Should Have*, *Could Have* e *Won't Have* para recorte do MVP.
9. **Aula Prática — Priorização e Gestão de Backlog** (4 slides): transição do escopo bruto para funcionalidades estruturadas e divisão em Sprints de 15 dias.
10. **Aulas 10 e 11 — Cronograma e Diagrama de Gantt** (19 e 13 slides): sequenciamento de atividades, dependências e acompanhamento de prazos.
11. **Engenharia de Software — Orientação a Objetos e Diagrama de Classes** (27 slides): classes, atributos, métodos, visibilidade e relacionamentos UML (associação, agregação e composição).

---

## 3. Fontes por Etapa

### Fase 1 — Descoberta
- **Slides do professor:**
  - *Atividade Prática — Da ideia ao projeto final* (slides 4 a 6): escolha do tema "Controle de estoque de uma lanchonete pequena" e estrutura da Etapa 1.
  - *Duplo Diamante e Pesquisa de Mercado* (slides 3 a 9): análise do contexto antes de propor a solução, evitando colocar funções fora da realidade do negócio.
  - *Aulas 7 e 8 — Gestão de Projetos* (slides 15 a 20): formato da declaração de Visão do Produto (*PARA / QUE / O / É UM / QUE / ≠ DE / O NOSSO PRODUTO*).
- **Fonte do Google:**
  - SEBRAE. *Ideias de Negócio: Como montar uma lanchonete*. Disponível em: https://bibliotecas.sebrae.com.br/chronus/ARQUIVOS_CHRONUS/IDEIAS_DE_NEGOCIO/PDFS/ideia-de-negocio_lanchonete.pdf — consultado para levantar os problemas mais comuns de estoque em lanchonetes pequenas (compras sem padrão, falta de controle de entrada/saída e perda de perecíveis).

### Fase 2 — Regras de Negócio, Partes Interessadas e Matriz RACI
- **Slides do professor:**
  - *Atividade Prática — Da ideia ao projeto final* (slide 7): exigências da Etapa 2 (regras de negócio, partes interessadas e aplicação da Matriz RACI).
  - *Partes Interessadas / Stakeholder* (slides 3 a 13): definição de partes interessadas pelo PMBOK, divisão entre primárias, secundárias e chave, matriz Interesse x Influência e níveis de engajamento (apoiador, neutro e resistente).
  - *Matriz GUT e Matriz RACI* (slides 3 e 4): definição dos papéis R, A, C e I e exemplo prático de montagem da tabela (incluindo acúmulo `R/A` quando quem executa também aprova).
- **Fontes do Google:**
  - ANVISA. *Cartilha sobre Boas Práticas para Serviços de Alimentação — Resolução RDC nº 216/2004*. Gov.br. Disponível em: https://www.gov.br/anvisa/pt-br/centraisdeconteudo/publicacoes/alimentos/manuais-guias-e-orientacoes/cartilha-boas-praticas-para-servicos-de-alimentacao.pdf/@@display-file/file — usada para fundamentar as regras de negócio de controle de validade de perecíveis (RN04 e RN05) e descarte de itens vencidos (RN06).
  - ASANA. *O que é um gráfico RACI? Exemplo prático de gerenciamento de projetos*. Disponível em: https://asana.com/pt/resources/raci-chart — consultada para revisar a regra de manter apenas um Aprovador (`A`) por linha na matriz, evitando conflito de decisão.

### Fase 3 — Escopo e Backlog
- **Slides do professor:**
  - *Atividade Prática — Da ideia ao projeto final* (slide 8): exigências da Etapa 3 (listar todos os requisitos e funcionalidades).
  - *Aulas 7 e 8 — Gestão de Requisitos* (slides 8 a 12): backlog do produto como lista priorizada, derivada de RN, PI, requisitos, escopo e funcionalidades.
  - *Técnica de Priorização — MoSCoW* (slides 1 a 8): categorias Must, Should, Could e Won't e uso para definir o MVP.
- **Fonte do Google:**
  - VALENTE, Marco Tulio. *Engenharia de Software Moderna*, cap. 3 — Requisitos. Disponível em: https://engsoftmoderna.info/cap3.html — consultada para separar requisitos funcionais (o que o sistema faz) de não funcionais (como ele se comporta).
