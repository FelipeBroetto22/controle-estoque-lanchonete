# Fase 4 — Backlog do MVP via SCRUM

**Projeto:** Sistema de Controle de Estoque para uma Lanchonete Pequena
**Disciplina:** Gestão de Projetos — Prof. Me. Cassiano Borim
**Aluno:** Felipe Broetto Araujo — RA 23167564-2 (trabalho individual)
**Entrega:** 05/11

---

## 1. Recorte do MVP

O MVP precisa provar a ideia principal da Fase 1: **a lanchonete consegue saber o que tem, ser avisada do que está acabando ou vencendo e registrar o que se perde**. Por isso o MVP é formado pelos 14 itens **Must** do backlog da Fase 3 (PB01 a PB14).

Testei se dava para tirar algum item do Must e não deu:
- Cada item de cadastro (PB02 a PB04) é necessário para uma entrada existir.
- Cada movimentação (PB05 a PB07) aplica uma RN diferente, então tirar uma deixa uma RN sem uso.
- Os alertas (PB09 e PB10) e a tela inicial (PB11) resolvem os problemas 2 e 3 da Fase 1, que são o motivo do projeto.
- PB13 (testes e logs) e PB14 (publicar online) são exigências da atividade.

| Entra no MVP | Fica fora do MVP |
|---|---|
| PB01 a PB14 (Must) | PB15 a PB17 (Should): só se sobrar tempo, começando pela lista de compras |
| | PB18 a PB20 (Could) |
| | PB21 a PB24 (Won't) |

**Total do MVP: 50 pontos** (soma das estimativas de PB01 a PB14).

---

## 2. Organização do SCRUM

Como o trabalho é individual, acumulo os papéis do Scrum e deixei isso explícito para não ficar confuso:

| Papel no Scrum | Quem faz |
|---|---|
| Product Owner (decide a prioridade do backlog) | Eu, ouvindo o dono da lanchonete (PI01) como referência de negócio |
| Scrum Master (cuida do processo) | Eu |
| Time de desenvolvimento | Eu |

**Cerimônias (Aula 8), adaptadas para uma pessoa só:**

| Cerimônia | Como faço |
|---|---|
| Planejamento da Sprint | No começo de cada sprint, escolho as histórias, divido em tarefas e abro uma Issue para cada história no GitHub |
| Reunião diária | 5 minutos por dia, anotando o que fiz, o que farei e o que está travando |
| Revisão da Sprint | No fim da sprint, rodo o sistema e confiro cada critério de aceite das histórias |
| Retrospectiva | Anoto o que funcionou, o que não funcionou e o que mudo na sprint seguinte |

**Quadro de tarefas:** To Do, In Progress e Done, usando o Projects do GitHub ligado às Issues.

---

## 3. Planejamento das Sprints e Margem de Cronograma

Organizei o cronograma com **meta de término na sexta-feira (04/12)**, mas deixando o **sábado (05/12) como margem de segurança (buffer)**, aplicando o controle de cronograma visto na Aula 10:

- **Planejamento principal (30/11 a 04/12):** as 3 sprints foram distribuídas para que todo o código e a documentação fiquem prontos até sexta-feira (04/12). As duas primeiras sprints têm 2 dias cada e a Sprint 3 concentra o fechamento na sexta-feira.
- **Como funciona a extensão até sábado (05/12):** como o projeto tem 50 pontos para uma pessoa só, qualquer imprevisto técnico (como ajuste de banco SQLite ou falha de teste nas regras de validade) pode empurrar parte da Sprint 2 ou da Sprint 3. Se isso acontecer, a Sprint 3 se estende até sábado (05/12). Se tudo terminar na sexta (04/12) conforme a meta, o sábado fica reservado apenas para testes finais no link público do Render, revisão dos documentos e envio tranquilo ao professor.

| Sprint | Período planejado | Margem se precisar estender | Meta da Sprint | Itens | Pontos |
|---|---|---|---|---|---|
| **Sprint 1** | seg 30/11 a ter 01/12 | até manhã de qua 02/12 | Base do sistema, cadastros e primeira versão online | PB01, PB02, PB03, PB04, PB14 | 15 |
| **Sprint 2** | qua 02/12 a qui 03/12 | até manhã de sex 04/12 | Registrar entrada, saída e perda aplicando as RNs, mostrar saldo e histórico | PB05, PB06, PB07, PB08, PB12 | 19 |
| **Sprint 3** | sex 04/12 | estende até sáb 05/12 | Alertas de estoque mínimo e validade, tela inicial, revisão geral e entrega | PB09, PB10, PB11 | 11 |
| Transversal | as 3 sprints | até sáb 05/12 | Testes com pytest (TDD) e logs em cada história | PB13 | 5 |

**Ordem das sprints:** respeita as dependências técnicas (Aula 10). Não dá para registrar entrada sem insumo cadastrado, e não dá para mostrar alerta sem saldo e validade calculados.

**Deploy cedo:** coloquei a publicação no Render (PB14) já na Sprint 1, só com a base e os cadastros. Assim qualquer problema de configuração de hospedagem aparece no começo da semana, e nas sprints seguintes o Render atualiza sozinho a cada merge.

**Plano de contingência caso aperte o prazo:** se mesmo usando a extensão de sábado (05/12) alguma tarefa atrasar, a tela separada de histórico (PB12) é simplificada para uma listagem direta das últimas movimentações, mantendo intactos os alertas da Sprint 3 (PB09 a PB11), que são o coração do problema da lanchonete.

---

## 4. Histórias de Usuário

Usei o formato da Aula 7 (**Como** [perfil], **quero** [ação], **para** [benefício]) e os **3 C's** (Cartão, Conversa, Confirmação). Os critérios de aceite estão em **Dado / Quando / Então**. As tarefas técnicas ficam abaixo de cada história.

### Sprint 1

**US01 — Estrutura do projeto (PB01)** · 3 pontos
- **História:** Como desenvolvedor, quero uma estrutura Flask separada em rotas, serviços e banco SQLite, para conseguir criar as funcionalidades sem misturar as regras com as telas.
- **Critérios de aceite:**
  - Dado que rodei o projeto, quando abro a página inicial no navegador, então ela carrega sem erro.
  - Dado que o banco não existe, quando o sistema inicia, então as tabelas são criadas sozinhas.
  - Dado que rodo `pytest`, então o teste inicial passa.
- **Tarefas:** criar pastas, configurar Flask, criar conexão e tabelas do SQLite, configurar `logging`, criar o primeiro teste.

**US02 — Cadastro de categorias (PB02)** · 2 pontos
- **História:** Como dono da lanchonete, quero cadastrar categorias de insumos (carnes, frios, bebidas, embalagens), para organizar o estoque.
- **Critérios de aceite:**
  - Dado que informei um nome novo, quando salvo, então a categoria aparece na lista.
  - Dado que o nome já existe, quando tento salvar, então o sistema avisa e não duplica.
  - Dado que a categoria tem insumos, quando tento excluir, então o sistema bloqueia.
- **Tarefas:** tabela, serviço, rotas de criar/listar/editar/excluir, tela, testes.

**US03 — Cadastro de fornecedores (PB03)** · 2 pontos
- **História:** Como dono da lanchonete, quero cadastrar meus fornecedores, para saber de quem comprei cada entrada.
- **Critérios de aceite:**
  - Dado que informei o nome do fornecedor, quando salvo, então ele aparece na lista.
  - Dado que o nome está vazio, quando tento salvar, então o sistema mostra erro.
  - Dado que o fornecedor já tem entradas, quando tento excluir, então o sistema bloqueia.
- **Tarefas:** tabela, serviço, rotas, tela, testes.

**US04 — Cadastro de insumos (PB04)** · 5 pontos
- **História:** Como dono da lanchonete, quero cadastrar cada insumo com unidade, categoria, fornecedor, estoque mínimo e se é perecível, para o sistema saber como controlar cada item.
- **Critérios de aceite:**
  - Dado que preenchi nome, unidade, categoria e estoque mínimo, quando salvo, então o insumo aparece na lista com saldo 0 (RN02).
  - Dado que o estoque mínimo é negativo, quando tento salvar, então o sistema recusa (RN03).
  - Dado que o insumo tem movimentações, quando tento excluir, então o sistema bloqueia.
  - Dado que marquei "perecível", então as entradas desse insumo vão exigir validade (RN04).
- **Tarefas:** tabela, validações no serviço, rotas, tela de lista e formulário, busca por nome, testes.

**US13 — Sistema online (PB14)** · 3 pontos
- **História:** Como professor avaliador, quero acessar o sistema por um link, para validar o MVP sem instalar nada.
- **Critérios de aceite:**
  - Dado o link público, quando abro no navegador, então a tela inicial carrega.
  - Dado o sistema online, então consigo cadastrar um insumo e registrar uma entrada.
  - Dado o link, então ele está no README e no e-mail da entrega.
- **Tarefas:** arquivo de dependências, comando de inicialização, configurar o Render, testar o fluxo no link, colocar o link no README.

### Sprint 2

**US05 — Registrar entrada com validade (PB05)** · 5 pontos
- **História:** Como atendente, quero registrar a entrada de mercadoria com quantidade e validade, para o saldo refletir o que chegou.
- **Critérios de aceite:**
  - Dado um insumo qualquer, quando registro uma entrada de 10 un, então o saldo aumenta em 10 (RN02).
  - Dado um insumo perecível, quando registro uma entrada sem validade, então o sistema recusa (RN04).
  - Dado um insumo perecível, quando informo uma validade já vencida, então o sistema recusa (RN04).
  - Dado que a quantidade é zero ou negativa, quando tento salvar, então o sistema recusa (RN02).
  - Dado que a entrada foi salva, então fica registrada como um lote com a validade informada.
- **Tarefas:** tabelas de movimentação e lote, serviço de entrada, rota e tela, testes (primeiro o teste, depois o código), log da operação.

**US06 — Registrar saída (PB06)** · 5 pontos
- **História:** Como chapeiro, quero dar baixa nos ingredientes que usei, para o saldo bater com o que tem na prateleira.
- **Critérios de aceite:**
  - Dado um saldo de 8 kg, quando registro uma saída de 3 kg, então o saldo passa a 5 kg (RN02).
  - Dado um saldo de 3 kg, quando tento sair 5 kg, então o sistema bloqueia e diz "Saldo insuficiente: restam 3 kg" (RN01).
  - Dado um insumo perecível com mais de um lote, quando registro uma saída, então o desconto começa pelo lote que vence primeiro (RN05).
  - Dado que a saída foi bloqueada, então o saldo continua igual e o erro vai para o log.
- **Tarefas:** serviço de saída com a regra do saldo, desconto por lote, rota e tela rápida, testes, log de erro.

**US07 — Registrar perda (PB07)** · 3 pontos
- **História:** Como chapeiro, quero registrar o que perdi (vencimento, queda, queima), para o dono saber quanto se perde e por quê.
- **Critérios de aceite:**
  - Dado que informei quantidade e motivo, quando registro a perda, então o saldo diminui (RN02).
  - Dado que o motivo está vazio, quando tento salvar, então o sistema recusa (RN06).
  - Dado que a perda é maior que o saldo, quando tento salvar, então o sistema bloqueia (RN01).
- **Tarefas:** serviço de perda, rota e tela, testes, log.

**US08 — Ver o saldo atual (PB08)** · 3 pontos
- **História:** Como dono da lanchonete, quero ver o saldo atual de cada insumo, para saber o que tenho sem precisar contar.
- **Critérios de aceite:**
  - Dado que existem entradas, saídas e perdas, quando abro a lista de insumos, então o saldo mostrado é entradas menos saídas e perdas (RN02).
  - Dado um insumo sem movimentação, então o saldo mostrado é 0.
- **Tarefas:** cálculo do saldo no serviço, coluna de saldo na tela, testes dos cálculos.

**US12 — Histórico de movimentações (PB12)** · 3 pontos
- **História:** Como dono da lanchonete, quero consultar o histórico de entradas, saídas e perdas, para descobrir o que aconteceu quando o estoque não bate.
- **Critérios de aceite:**
  - Dado que existem movimentações, quando abro o histórico, então vejo data, tipo, insumo, quantidade e motivo.
  - Dado o histórico, então as movimentações mais novas aparecem primeiro.
  - Dado uma movimentação bloqueada, então ela não aparece no histórico.
- **Tarefas:** consulta no serviço, tela com tabela, testes.

### Sprint 3

**US09 — Alerta de estoque mínimo (PB09)** · 3 pontos
- **História:** Como dono da lanchonete, quero ser avisado quando um insumo chegar no estoque mínimo, para comprar antes de faltar.
- **Critérios de aceite:**
  - Dado um mínimo de 5 e saldo de 5, então o insumo aparece em alerta (RN03).
  - Dado um mínimo de 5 e saldo de 6, então o insumo não aparece em alerta.
  - Dado que fiz uma entrada e o saldo passou do mínimo, então o alerta some.
- **Tarefas:** consulta dos insumos em alerta no serviço, destaque visual, testes.

**US10 — Alerta de validade (PB10)** · 5 pontos
- **História:** Como chapeiro, quero ver o que está perto de vencer, para usar esses itens primeiro e não jogar comida fora.
- **Critérios de aceite:**
  - Dado um lote que vence em até 3 dias e ainda tem saldo, então ele aparece em "vence em breve" (RN05).
  - Dado um lote vencido que ainda tem saldo, então ele aparece em "vencidos" (RN05).
  - Dado um lote sem saldo, então ele não aparece em nenhum dos dois.
  - Dado um lote que vence em mais de 3 dias, então ele não aparece.
- **Tarefas:** consulta dos lotes por validade, regra dos 3 dias no serviço, testes com datas diferentes.

**US11 — Tela inicial com alertas (PB11)** · 3 pontos
- **História:** Como dono da lanchonete, quero ver os alertas assim que abro o sistema, para saber o que precisa de atenção hoje.
- **Critérios de aceite:**
  - Dado que existem alertas, quando abro a tela inicial, então vejo as listas de estoque mínimo, vence em breve e vencidos.
  - Dado que não há nenhum alerta, então a tela mostra uma mensagem de que está tudo em ordem.
  - Dado a tela no celular, então as listas continuam legíveis (RNF02).
- **Tarefas:** rota e template da tela inicial, links para registrar entrada, saída e perda, teste de integração da rota.

**US14 — Testes e logs (PB13)** · 5 pontos, distribuídos nas 3 sprints
- **História:** Como desenvolvedor, quero testes automatizados e logs nas regras de estoque, para achar e corrigir erros rápido.
- **Critérios de aceite:**
  - Dado `pytest`, então os testes das RN01 a RN06 passam.
  - Dado uma operação bloqueada por regra, então o log registra qual regra barrou e em qual insumo.
  - Dado o GitHub Actions, então o `pytest` roda a cada Pull Request.
- **Tarefas:** escrever cada teste antes do código (Red, Green e Refactor), configurar `logging`, criar o workflow do GitHub Actions.

---

## 5. Conferência INVEST

Conferi as histórias com o INVEST da Aula 7:

| Letra | Pergunta | Resultado |
|---|---|---|
| **I** (Independente) | A história pode ser feita sem depender de outra? | Quase todas dependem de uma anterior, por isso a ordem das sprints. Dentro de cada sprint elas não se bloqueiam |
| **N** (Negociável) | Dá para conversar sobre os detalhes? | Sim. Ex.: o limite de 3 dias para vencimento pode mudar |
| **V** (Valiosa) | Entrega valor para uma PI? | Sim. Cada história está ligada a uma PI e a uma RN |
| **E** (Estimável) | Dá para estimar o tamanho? | Sim, em pontos de 1 a 8 |
| **S** (Pequena) | Cabe numa sprint? | Sim. A maior tem 5 pontos |
| **T** (Testável) | Tem critério de aceite que dá para verificar? | Sim, todas têm Dado/Quando/Então |

---

## 6. Definition of Done (DoD)

Uma história só vai para **Done** quando:

1. O código está na branch `feature/...` e passou por Pull Request para a `develop`.
2. Os testes da história foram escritos antes do código e todos passam com `pytest`.
3. Todos os critérios de aceite foram conferidos no sistema rodando.
4. As regras de negócio da história estão na camada de serviço, e não nas rotas.
5. Operações importantes e erros geram log com `logging`.
6. A mensagem de erro, quando existir, está em português e diz o que fazer.
7. A tela funciona no computador e no celular.
8. O commit segue o padrão Conventional Commits.
9. O workflow do GitHub Actions passou.
10. A Issue da história foi fechada pelo Pull Request.

---

## 7. Issues e quadro no GitHub

Cada história vira uma Issue com o título `US0X — nome`, o texto da história, os critérios de aceite como checklist e a label da sprint (`sprint-1`, `sprint-2` ou `sprint-3`). O Pull Request fecha a Issue com `Closes #número`.

| Issue | Sprint | Branch sugerida |
|---|---|---|
| US01 Estrutura do projeto | 1 | `feature/estrutura-projeto` |
| US02 Categorias | 1 | `feature/categorias` |
| US03 Fornecedores | 1 | `feature/fornecedores` |
| US04 Insumos | 1 | `feature/insumos` |
| US05 Entrada | 2 | `feature/entrada-estoque` |
| US06 Saída | 2 | `feature/saida-estoque` |
| US07 Perda | 2 | `feature/perda-estoque` |
| US08 Saldo | 2 | `feature/saldo-atual` |
| US09 Alerta de mínimo | 3 | `feature/alerta-minimo` |
| US10 Alerta de validade | 3 | `feature/alerta-validade` |
| US11 Tela inicial | 3 | `feature/tela-inicial` |
| US12 Histórico | 2 | `feature/historico` |
| US13 Sistema online | 1 | `feature/deploy-render` |
| US14 Testes e logs | 1 a 3 | `feature/testes-logs` |

---

## 8. Referências usadas nesta fase

- **Slides da disciplina:** *Atividade Prática* (slide 9, Etapa 4), *Aulas 7 e 8* (histórias de usuário, critérios de aceite, 3 W's, 3 C's, INVEST, tarefa, SCRUM e cerimônias) e *Técnica de Priorização — MoSCoW* (uso para definir o MVP).
- **Fonte externa:** *Guia do Scrum*, de Ken Schwaber e Jeff Sutherland, para os papéis, as cerimônias e a Definition of Done (detalhado em [fontes.md](fontes.md)).
