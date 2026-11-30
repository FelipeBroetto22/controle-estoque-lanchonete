# Fase 1 — Descoberta

**Projeto:** Sistema de Controle de Estoque para uma Lanchonete Pequena
**Disciplina:** Gestão de Projetos — Prof. Me. Cassiano Borim
**Aluno:** Felipe Broetto Araujo — RA 23167564-2 (trabalho individual)
**Entrega:** 05/11

## Cenário da lanchonete

O projeto considera a rotina de uma lanchonete pequena de bairro com a seguinte estrutura:

- Equipe enxuta formada pelo dono, um chapeiro e dois atendentes.
- Cardápio com lanches, porções e bebidas, usando principalmente pão, carne, queijo, presunto, ovo, tomate, alface, molhos e embalagens.
- Controle atual feito apenas de cabeça e em caderno de papel, contando os itens na hora de sair para comprar.
- Compras divididas entre mais de um fornecedor (atacadista, padaria e distribuidora de bebidas).

## 1. Problemas

1. **O caderno nunca bate com o que tem na prateleira.** Quem pega ingrediente nem sempre anota, então o saldo do papel fica errado.
2. **Falta ingrediente na hora do movimento.** O pão ou o queijo acaba no meio do sábado e o dono só descobre quando o cliente já pediu. A venda é perdida.
3. **Perecíveis vencem sem ninguém perceber.** Carne, queijo, presunto e tomate passam da validade no fundo da geladeira e vão para o lixo.
4. **Compra sem critério.** O dono compra "pelo olho". Às vezes compra demais de um item (que estraga) e de menos de outro (que acaba).
5. **Não existe registro de perdas.** Queda, vencimento e erro de preparo somem sem registro, e o dono não sabe quanto dinheiro está perdendo.
6. **Sem histórico.** Não dá para saber quem retirou, quanto e quando. Quando o estoque some, não há como investigar.

## 2. Solução desejada (pela parte interessada)

O que o dono pediria, nas palavras dele:

> "Quero saber o que eu tenho sem precisar contar tudo, ser avisado quando um item estiver acabando e não jogar mais comida fora."

Ou seja, ele quer uma coisa fácil de usar, que dê para os funcionários operarem sem treinamento longo, e que mostre pouca informação mas a certa: saldo, o que está acabando e o que está vencendo.

## 3. Solução planejada (ideal para o caso)

Um sistema web simples, acessado pelo navegador do computador ou do celular da lanchonete, com:

- Cadastro de **insumos**, com categoria, fornecedor, unidade de medida (kg, un, L), estoque mínimo e se é perecível.
- Registro de **movimentações**: entrada (compra), saída (uso na cozinha) e perda (vencimento, queda, erro). O saldo é calculado a partir dessas movimentações, então ninguém altera o saldo "na mão".
- **Validade** nos lotes de entrada dos perecíveis, com lista do que está perto de vencer.
- **Alerta de estoque mínimo** na tela inicial.
- **Bloqueio de saída maior que o saldo**, para o estoque nunca ficar negativo.
- **Histórico** de movimentações com data e motivo.

Fica fora do primeiro MVP (vai para o backlog na Fase 3): baixa automática por venda, ficha técnica dos lanches, pedido de compra ao fornecedor, controle financeiro e login por perfil.

### Visão do produto (formato visto na Aula 7)

- **PARA** donos de lanchonetes pequenas
- **QUE** perdem venda e jogam comida fora por falta de controle do estoque
- **O** Estoque da Lanchonete
- **É UM** sistema web de controle de estoque
- **QUE** registra entradas, saídas e perdas, avisa quando o insumo está acabando ou vencendo e impede saldo negativo
- **≠ DE** planilhas e cadernos, que dependem de alguém lembrar de atualizar e não avisam nada
- **O NOSSO PRODUTO** é simples o bastante para ser usado no balcão em poucos cliques, sem precisar de sistema de vendas nem de nota fiscal

## 4. Classificação pela motivação

Para classificar o projeto entre as cinco motivações vistas na disciplina (ideação, oportunidade, desejo, necessidade e interesse), considerei o seguinte critério para cada uma:

| Motivação | Quando o projeto nasce por causa de... |
|---|---|
| Ideação | uma ideia que alguém teve, sem um problema claro por trás |
| Oportunidade | uma chance de mercado ou de ganho que apareceu |
| Desejo | algo que alguém quer ter, mas que não faz falta hoje |
| Necessidade | um problema real que já causa prejuízo e precisa ser resolvido |
| Interesse | curiosidade ou vontade de aprender/testar algo |

**Classificação de cada item:**

| Item | Motivação |
|---|---|
| Problemas 1 a 6 (estoque errado, falta, vencimento, compra sem critério, perdas, sem histórico) | Necessidade |
| Solução desejada (saber o que tem, ser avisado, não jogar comida fora) | Necessidade |
| Solução planejada, parte principal (cadastro, movimentações, alerta mínimo, bloqueio de saldo negativo) | Necessidade |
| Solução planejada, extras futuros (ficha técnica, pedido ao fornecedor) | Oportunidade |

**Motivação predominante do projeto: NECESSIDADE.**

## 5. Justificativa

É necessidade porque a lanchonete já perde dinheiro hoje: perde venda quando o ingrediente acaba e perde comida quando vence. Não é um "seria legal ter". Se nada mudar, o prejuízo continua todo mês.

Não classifiquei como desejo porque o dono não quer o sistema por conforto, quer por causa do prejuízo. Também não é ideação nem interesse, porque o problema existe antes do projeto. A oportunidade aparece só nos extras (ficha técnica e pedido de compra), que podem virar melhorias depois que o controle básico estiver funcionando.

Por isso o MVP vai focar só no que resolve a necessidade: saber o saldo, avisar o mínimo, controlar validade e registrar perdas.

## 6. Referências usadas nesta fase

- **Slides da disciplina:** PDF da *Atividade Prática — Da ideia ao projeto final* (slides 4 a 6), aula *Duplo Diamante e Pesquisa de Mercado* (slides 3 a 9) e *Aulas 7 e 8 — Gestão de Projetos* (slides 13 a 20, modelo de Visão do Produto).
- **Fonte externa:** SEBRAE — *Ideias de Negócio: Como montar uma lanchonete* (detalhado em [fontes.md](fontes.md)).

