# Fase 3 — Escopo e Backlog Completos

**Projeto:** Sistema de Controle de Estoque para uma Lanchonete Pequena
**Disciplina:** Gestão de Projetos — Prof. Me. Cassiano Borim
**Aluno:** Felipe Broetto Araujo — RA 23167564-2 (trabalho individual)
**Entrega:** 05/11

Seguindo o fluxo visto na Aula 7 (Regras de Negócio + Partes Interessadas → Requisitos → Escopo → Funcionalidades → Backlog do Produto), esta fase parte das 6 RNs e das 6 PIs da Fase 2.

---

## 1. Escopo

### O que o sistema faz (dentro do escopo)
- Cadastro de insumos, categorias e fornecedores.
- Registro de entradas, saídas e perdas, com o saldo calculado a partir delas.
- Controle de validade dos perecíveis, por lote de entrada.
- Alertas de estoque mínimo e de vencimento na tela inicial.
- Histórico de movimentações.
- Sistema web simples, usado pelo navegador do computador ou do celular da lanchonete.

### O que o sistema não faz (fora do escopo)
- Vendas, caixa, nota fiscal e controle financeiro.
- Baixa automática do estoque a partir das vendas (ficha técnica dos lanches).
- Pedido de compra enviado direto ao fornecedor.
- Login com perfis de usuário.
- Aplicativo de celular. O sistema só roda no navegador.

---

## 2. Requisitos Funcionais (RF)

Os RFs dizem **o que** o sistema deve fazer. Coloquei entre parênteses a RN da Fase 2 que cada um atende.

| ID | Requisito funcional | RN |
|---|---|---|
| RF01 | Cadastrar insumo com nome, unidade de medida (kg, un, L), categoria, fornecedor, estoque mínimo e se é perecível | RN03 |
| RF02 | Listar, buscar, editar e excluir insumos. Só pode excluir insumo que ainda não tem movimentações | RN02 |
| RF03 | Cadastrar, listar, editar e excluir categorias (ex.: carnes, frios, bebidas, embalagens) | — |
| RF04 | Cadastrar, listar, editar e excluir fornecedores | — |
| RF05 | Registrar entrada de insumo com quantidade, data e fornecedor. Para perecíveis, a validade é obrigatória e não pode estar vencida | RN02, RN04 |
| RF06 | Registrar saída de insumo para uso na cozinha, bloqueando quando a quantidade for maior que o saldo | RN01, RN02 |
| RF07 | Registrar perda de insumo com motivo obrigatório, bloqueando quando a quantidade for maior que o saldo | RN01, RN02, RN06 |
| RF08 | Calcular e mostrar o saldo atual de cada insumo a partir das movimentações | RN02 |
| RF09 | Na saída e na perda de perecíveis, descontar primeiro do lote que vence antes | RN05 |
| RF10 | Mostrar alerta de reposição para os insumos com saldo menor ou igual ao estoque mínimo | RN03 |
| RF11 | Mostrar alerta dos lotes que vencem em até 3 dias e dos lotes já vencidos | RN05 |
| RF12 | Mostrar uma tela inicial com os alertas de estoque mínimo e de validade | RN03, RN05 |
| RF13 | Consultar o histórico de movimentações (data, tipo, insumo, quantidade e motivo) | RN02 |
| RF14 | Filtrar o histórico por insumo, tipo de movimentação e período | — |
| RF15 | Gerar lista de compras sugerida com os insumos abaixo do mínimo | RN03 |
| RF16 | Gerar relatório de perdas por período, somando por motivo | RN06 |
| RF17 | Ajustar o saldo a partir de uma contagem física (inventário) | — |
| RF18 | Exportar o histórico e o saldo em arquivo CSV | — |
| RF19 | Informar o custo de cada entrada e mostrar o valor total do estoque | — |
| RF20 | Login com perfis (dono e funcionário) | — |
| RF21 | Dar baixa automática nos insumos a partir de uma venda, usando a ficha técnica dos lanches | — |
| RF22 | Gerar e enviar pedido de compra ao fornecedor | — |
| RF23 | Enviar aviso de estoque mínimo ou vencimento por WhatsApp ou e-mail | — |

---

## 3. Requisitos Não Funcionais (RNF)

Os RNFs dizem **como** o sistema deve se comportar: qualidade, limites e tecnologia.

| ID | Categoria | Requisito não funcional |
|---|---|---|
| RNF01 | Usabilidade | Registrar uma entrada, saída ou perda deve levar no máximo 3 telas e poucos cliques, porque o chapeiro usa o sistema com pressa |
| RNF02 | Usabilidade | As telas devem funcionar bem no celular e no computador (layout responsivo com Bootstrap) |
| RNF03 | Usabilidade | Textos e mensagens de erro em português, simples e dizendo o que fazer (ex.: "Saldo insuficiente: restam 3 kg") |
| RNF04 | Desempenho | As telas principais devem carregar em até 2 segundos com a base de uma lanchonete pequena |
| RNF05 | Confiabilidade | O saldo nunca pode ficar negativo. A movimentação e a atualização do lote devem ser gravadas juntas ou nenhuma delas |
| RNF06 | Confiabilidade | As regras de negócio ficam na camada de serviço, e não nas telas, para valerem também nos testes |
| RNF07 | Manutenibilidade | Código separado em rotas, serviços e acesso ao banco, em português e sem complicação |
| RNF08 | Testabilidade | As RNs críticas (RN01 a RN06) devem ter testes automatizados com pytest |
| RNF09 | Rastreabilidade | Entradas, saídas, perdas e erros devem gerar log com a biblioteca `logging` do Python |
| RNF10 | Segurança | Validar todos os dados dos formulários no servidor e usar consultas SQL parametrizadas |
| RNF11 | Portabilidade | Rodar no navegador, sem instalar nada no celular ou no computador da lanchonete |
| RNF12 | Tecnologia | Python com Flask, banco SQLite e telas em Jinja2 com Bootstrap |
| RNF13 | Disponibilidade | Ficar online em hospedagem simples (Render) para o professor validar pelo link |
| RNF14 | Dados | Guardar os dados em um único arquivo SQLite, de fácil backup |

---

## 4. Funcionalidades identificadas

Agrupei os RFs em funcionalidades, como mostra o slide de Backlog do Produto da Aula 7:

| Grupo | Funcionalidades |
|---|---|
| **Cadastros** | Insumos (RF01, RF02), categorias (RF03), fornecedores (RF04) |
| **Movimentações** | Entrada com lote e validade (RF05), saída (RF06), perda com motivo (RF07), baixa pelo lote que vence primeiro (RF09) |
| **Saldo e alertas** | Saldo atual (RF08), estoque mínimo (RF10), validade (RF11), tela inicial (RF12) |
| **Consultas e relatórios** | Histórico (RF13), filtros (RF14), lista de compras (RF15), relatório de perdas (RF16) |
| **Apoio ao controle** | Inventário (RF17), exportar CSV (RF18), custo e valor do estoque (RF19) |
| **Futuro** | Login e perfis (RF20), baixa por venda (RF21), pedido ao fornecedor (RF22), aviso por WhatsApp/e-mail (RF23) |

---

## 5. Product Backlog priorizado

Usei o **MoSCoW** da aula de Priorização, que separa os itens em Must (crítico, sem ele o produto não funciona), Should (importante, mas não essencial agora), Could (desejável) e Won't (não será feito agora). A coluna de estimativa usa pontos de 1 a 8, só para comparar o tamanho dos itens entre si. A lista está ordenada do mais importante para o menos importante, e a ordem leva em conta o que depende de quê (por exemplo, cadastro vem antes de movimentação).

| # | ID | Item | Tipo | RF / RNF | MoSCoW | Pontos | Justificativa |
|---|---|---|---|---|---|---|---|
| 1 | PB01 | Estrutura do projeto Flask e banco SQLite | Técnico | RNF07, RNF12, RNF14 | Must | 3 | Sem a base do sistema nada mais pode ser feito |
| 2 | PB02 | Cadastro de categorias | Funcionalidade | RF03 | Must | 2 | O insumo precisa de uma categoria. É pequeno e libera o cadastro de insumos |
| 3 | PB03 | Cadastro de fornecedores | Funcionalidade | RF04 | Must | 2 | A entrada de mercadoria precisa saber de quem foi comprada |
| 4 | PB04 | Cadastro de insumos | Funcionalidade | RF01, RF02 | Must | 5 | É o centro do sistema. Define estoque mínimo e se é perecível (RN03, RN04) |
| 5 | PB05 | Registrar entrada com lote e validade | Funcionalidade | RF05 | Must | 5 | Sem entrada não existe saldo. Aplica RN02 e RN04 |
| 6 | PB06 | Registrar saída com bloqueio de saldo negativo | Funcionalidade | RF06, RF09 | Must | 5 | Resolve o problema do caderno que nunca bate. Aplica RN01 e RN02 |
| 7 | PB07 | Registrar perda com motivo | Funcionalidade | RF07 | Must | 3 | Resolve o problema de perdas sem registro. Aplica RN06 |
| 8 | PB08 | Saldo atual dos insumos | Funcionalidade | RF08 | Must | 3 | É a resposta principal que o dono quer: "o que eu tenho agora?" |
| 9 | PB09 | Alerta de estoque mínimo | Funcionalidade | RF10 | Must | 3 | Evita faltar ingrediente na hora do movimento (RN03) |
| 10 | PB10 | Alerta de validade (3 dias e vencidos) | Funcionalidade | RF11 | Must | 5 | Evita jogar comida fora sem ninguém perceber (RN05) |
| 11 | PB11 | Tela inicial com os alertas | Funcionalidade | RF12 | Must | 3 | Junta os alertas num lugar só, que o dono vê assim que abre o sistema |
| 12 | PB12 | Histórico de movimentações | Funcionalidade | RF13 | Must | 3 | Resolve o problema de não saber quem retirou o quê. É barato, pois as movimentações já estão gravadas |
| 13 | PB13 | Testes com pytest e logs com logging | Técnico | RNF08, RNF09 | Must | 5 | Garante que as RNs funcionam e ajuda a achar erros de estoque |
| 14 | PB14 | Publicar o sistema online no Render | Técnico | RNF11, RNF13 | Must | 3 | A atividade pede um link para validação do MVP |
| 15 | PB15 | Lista de compras sugerida | Funcionalidade | RF15 | Should | 3 | Ajuda o dono a comprar com critério, mas ele já enxerga o alerta de mínimo |
| 16 | PB16 | Filtros no histórico | Funcionalidade | RF14 | Should | 2 | Facilita achar uma movimentação, mas o histórico completo já resolve o essencial |
| 17 | PB17 | Relatório de perdas por período | Funcionalidade | RF16 | Should | 3 | Mostra quanto se perde e por qual motivo. Depende de já existir bastante registro |
| 18 | PB18 | Inventário (ajuste por contagem física) | Funcionalidade | RF17 | Could | 5 | Útil no dia a dia, mas exige uma regra nova além das RN01 a RN06 |
| 19 | PB19 | Exportar histórico e saldo em CSV | Funcionalidade | RF18 | Could | 2 | Conveniência para quem quer abrir no Excel |
| 20 | PB20 | Custo das entradas e valor do estoque | Funcionalidade | RF19 | Could | 5 | Dá visão financeira, mas o foco do MVP é quantidade e validade |
| 21 | PB21 | Login e perfis de usuário | Funcionalidade | RF20 | Won't | 8 | Complica o sistema e a lanchonete pequena tem poucos usuários de confiança |
| 22 | PB22 | Baixa automática por venda (ficha técnica) | Funcionalidade | RF21 | Won't | 8 | Exige cardápio, receitas e integração com vendas. É outro projeto |
| 23 | PB23 | Pedido de compra ao fornecedor | Funcionalidade | RF22 | Won't | 8 | Depende da lista de compras já estar validada |
| 24 | PB24 | Aviso por WhatsApp ou e-mail | Funcionalidade | RF23 | Won't | 5 | Precisa de serviço externo, e o alerta na tela já cobre a necessidade |

### Resumo do MoSCoW
- **Must (14 itens):** PB01 a PB14. É o que resolve a necessidade classificada na Fase 1.
- **Should (3 itens):** PB15 a PB17. Melhoram o controle depois que o básico estiver funcionando.
- **Could (3 itens):** PB18 a PB20. Entram só se sobrar tempo.
- **Won't (4 itens):** PB21 a PB24. Ficam registrados para uma versão futura.

### Como o backlog responde às partes interessadas
- **Dono (PI01):** saldo, alertas e lista de compras (PB08 a PB11, PB15).
- **Chapeiro (PI03) e atendente (PI04):** telas simples de entrada, saída e perda (PB05 a PB07). Por isso o RNF01 limita o número de cliques.
- **Fornecedores (PI05):** cadastro para identificar a origem das entradas (PB03).
- **Clientes (PI06):** não usam o sistema, mas ganham com menos falta de item e com ingredientes dentro da validade (PB09, PB10).

### Limite do que o MVP vai provar
O Must tem 14 itens, o que é bastante para uma pessoa só. Na Fase 4 vou testar se tudo cabe no MVP ou se algum item precisa ser empurrado para depois.

---

## 6. Referências usadas nesta fase

- **Slides da disciplina:** *Aulas 7 e 8 — Gestão de Requisitos* (fluxo RN, PI, requisitos, escopo, funcionalidades e backlog; slides de Backlog do Produto), *Técnica de Priorização — MoSCoW* e *Atividade Prática* (slide 8, Etapa 3).
- **Fonte externa:** capítulo de Requisitos do livro *Engenharia de Software Moderna*, para a diferença entre requisitos funcionais e não funcionais (detalhado em [fontes.md](fontes.md)).
