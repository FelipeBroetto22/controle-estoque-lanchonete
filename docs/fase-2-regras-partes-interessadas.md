# Fase 2 — Regras de Negócio e Partes Interessadas

**Projeto:** Sistema de Controle de Estoque para uma Lanchonete Pequena
**Disciplina:** Gestão de Projetos — Prof. Me. Cassiano Borim
**Aluno:** Felipe Broetto Araujo — RA 23167564-2 (trabalho individual)
**Entrega:** 05/11

---

## 1. Regras de Negócio (RN)

Pensei nas regras abaixo olhando para a rotina real de uma lanchonete pequena: quem usa o sistema no balcão ou na cozinha está com pressa, então o próprio software precisa travar erros comuns (como tirar mais do que existe ou esquecer validade de carne e frios).

- **RN01 — Proibição de estoque negativo:** O sistema não pode aceitar uma saída para uso ou um registro de perda quando a quantidade informada for maior que o saldo atual daquele insumo. Se o chapeiro tentar dar baixa de 5 kg de queijo e o sistema marcar apenas 3 kg, a operação é bloqueada com aviso na tela.
- **RN02 — Saldo alterado somente por movimentações válidas:** O saldo de um insumo começa em zero no cadastro e não pode ser editado direto num campo de texto. Ele só muda por movimentações com quantidade maior que zero: **Entrada** (soma no saldo), **Saída** (subtrai) ou **Perda** (subtrai). Fiz assim para nenhuma diferença de estoque sumir sem deixar rastro no histórico.
- **RN03 — Alerta automático de estoque mínimo:** Todo insumo deve ter uma quantidade mínima cadastrada (maior ou igual a zero). Sempre que o saldo atual ficar menor ou igual a esse valor mínimo, o insumo passa a aparecer com alerta de reposição na tela inicial para orientar a lista de compras do dono.
- **RN04 — Data de validade obrigatória para perecíveis:** Insumos marcados como perecíveis (como carnes, frios, laticínios, hortifrúti e molhos) exigem data de validade em toda movimentação de **Entrada**. O sistema também não aceita cadastrar a entrada de um lote cuja validade já esteja vencida na data do lançamento.
- **RN05 — Aviso de vencimento próximo (regra PVPS):** O sistema deve destacar na tela inicial os lotes de perecíveis que vencem nos próximos **3 dias**, para a cozinha usar esses itens primeiro (Primeiro que Vence, Primeiro que Sai, conforme boas práticas da RDC nº 216/2004 da ANVISA), além de sinalizar separadamente os lotes já vencidos para descarte.
- **RN06 — Motivo obrigatório no registro de perdas:** Toda movimentação do tipo **Perda** exige o preenchimento de um motivo (ex.: vencimento, queda no chão, queima na chapa ou embalagem danificada). Nas entradas e saídas normais a observação é opcional, para não atrasar o trabalho da equipe.

---

## 2. Partes Interessadas (PI)

Seguindo os slides da aula de *Stakeholders* (definição do PMBOK, divisão em primárias, secundárias e chave, análise de Interesse x Influência e engajamento), mapeei 6 partes interessadas para o projeto:

| Código | Parte Interessada | Tipo | Interesse x Influência | Engajamento inicial | Papel e principal interesse no projeto |
|---|---|---|---|---|---|
| **PI01** | **Dono da Lanchonete** (Patrocinador) | Chave (*Key*) | Alto interesse / Alta influência (*Envolver ativamente*) | Apoiador | Autoriza o projeto, define estoques mínimos, faz as compras e quer parar de perder venda e mercadoria vencida. |
| **PI02** | **Gerente / Desenvolvedor do Projeto** (Aluno) | Chave (*Key*) | Alto interesse / Alta influência (*Envolver ativamente*) | Apoiador | Levanta os requisitos, modela o banco, programa o sistema, cria os testes automatizados e coloca o MVP no ar. |
| **PI03** | **Chapeiro / Cozinheiro** | Primária (*Primary*) | Alto interesse / Média influência (*Manter informado e ouvir*) | Neutro a Resistente | Usa os ingredientes todo dia e registra baixas e perdas; precisa de telas rápidas para o sistema não atrapalhar o preparo dos lanches. |
| **PI04** | **Atendente de Balcão** | Primária (*Primary*) | Médio interesse / Baixa influência (*Manter informado*) | Apoiador | Ajuda a conferir entregas rápidas (pão, bebidas, embalagens), lança entradas e avisa o dono quando vê alertas no painel. |
| **PI05** | **Fornecedores** (Padaria, Atacadista, Distribuidora) | Secundária (*Secondary*) | Baixo interesse / Baixa influência (*Monitorar*) | Neutro | Entregam os insumos; são impactados porque os pedidos da lanchonete passam a ser feitos com antecedência e não mais de última hora. |
| **PI06** | **Clientes da Lanchonete** | Secundária (*Secondary*) | Médio interesse / Baixa influência (*Monitorar*) | Neutro | Não acessam o sistema, mas são afetados diretamente pela disponibilidade dos lanches no cardápio e pela qualidade/validade dos ingredientes. |

*(Obs.: A Vigilância Sanitária municipal também atua como entidade externa reguladora nas regras de validade dos alimentos, que já foram traduzidas nas regras RN04 e RN05).*

---

## 3. Matriz RACI

A matriz abaixo cruza as 6 partes interessadas com as entregas do projeto e os processos principais de controle de estoque.

**Legenda dos papéis (conforme aula de Matriz RACI):**
- **R (Responsável):** quem executa a tarefa na prática.
- **A (Aprovador):** quem responde pela entrega e dá a palavra final (mantive apenas um `A` por linha para não gerar dúvida de quem decide; onde o dono executa e decide sozinho, usei `R/A`, como no exemplo do slide da aula).
- **C (Consultado):** quem é ouvido antes ou durante a atividade para passar informações.
- **I (Informado):** quem recebe o aviso ou resultado da atividade.
- **`-` (Não aplicável):** quando aquela parte interessada não participa daquela tarefa interna.

| Entrega / Processo | PI01 Dono | PI02 Dev / GP | PI03 Chapeiro | PI04 Atendente | PI05 Fornecedores | PI06 Clientes |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| 1. Levantamento do problema e das Regras de Negócio | A | R | C | C | I | - |
| 2. Definição do escopo e priorização do backlog (MVP) | A | R | C | I | - | - |
| 3. Desenvolvimento do software e testes automatizados | A | R | I | I | - | - |
| 4. Validação prática do MVP na rotina da lanchonete | A | C | R | R | - | - |
| 5. Cadastro inicial de insumos, categorias e estoque mínimo | A | C | C | R | C | - |
| 6. Conferência e lançamento de entradas (compras e validade) | A | - | I | R | I | - |
| 7. Baixa diária de uso na cozinha e registro de perdas | A | - | R | I | - | I |
| 8. Análise dos alertas de estoque mínimo e pedido de reposição | R/A | - | C | C | I | - |

### Por que a matriz foi dividida assim
- O **Dono (PI01)** concentra o papel de **Aprovador (`A`)** em todas as linhas porque a lanchonete é pequena e as decisões de escopo e de compras passam direto por ele. Na compra de reposição (item 8), ele acumula `R/A` porque é ele mesmo quem olha os alertas e fecha o pedido com o fornecedor.
- O **Chapeiro (PI03)** e o **Atendente (PI04)** entram como **Consultados (`C`)** já no levantamento de regras e no cadastro inicial, porque são eles que sabem quais medidas fazem sentido no dia a dia (quilo, pacote, unidade) e onde costumam acontecer perdas. Isso também ajuda a diminuir a resistência de uso do chapeiro.
- Os **Fornecedores (PI05)** e **Clientes (PI06)** ficam com traço (`-`) nas tarefas internas de engenharia de software, aparecendo apenas onde há contato real: informação de unidades/entregas, recebimento de pedidos de compra e reflexo de falta de item no cardápio.

---

## 4. Referências usadas nesta fase

- **Slides da disciplina:** *Atividade Prática — Da ideia ao projeto final* (slide 7), *Partes Interessadas / Stakeholder* (slides 3 a 13) e *Matriz GUT e Matriz RACI* (slides 3 e 4).
- **Fontes externas:** Cartilha de Boas Práticas da ANVISA (RDC nº 216/2004) e guia prático de Matriz RACI da Asana. Links completos em [fontes.md](fontes.md).
