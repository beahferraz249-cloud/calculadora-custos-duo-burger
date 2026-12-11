# Calculadora de Custos — Duo Burger

Programa em Python que calcula o **custo, o lucro e a margem** de cada lanche da
hamburgueria Duo Burger, usando os preços reais dos fornecedores.

## O que ele faz

- **Tabela de custos e lucros**: mostra, para cada lanche, o custo de produção,
  o preço no iFood, o lucro no iFood (já com a comissão de 23% descontada),
  a margem e o lucro no WhatsApp (sem comissão).
- **Lucro de uma venda**: escolhe o lanche, o canal (iFood ou WhatsApp) e a
  quantidade, e o programa mostra faturamento, comissão, custo total e lucro total.

## Como rodar

Precisa só do Python 3 instalado, sem nenhuma biblioteca externa:

```bash
python3 calculadora_custos.py
```

## Como o cálculo funciona

1. Cada ingrediente tem um preço por unidade (por grama, por fatia, por sachê).
   Ex.: blend R$ 36,90/kg, pão brioche R$ 1,98 cada, fatia de queijo R$ 0,84.
2. Cada lanche tem uma receita com a quantidade de cada ingrediente.
   Ex.: Gran Duo = 300 g de blend + 1 pão + 2 fatias de queijo + 2 sachês + embalagem.
3. O custo do lanche é a soma dos ingredientes.
4. O lucro é `preço × (1 − comissão) − custo`. No iFood a comissão é 23%;
   no WhatsApp não há comissão.

## Dados usados

Preços reais dos fornecedores da Duo Burger (nov/2026):

- **City Prime**: blend R$ 36,90/kg, bacon R$ 35,90/kg
- **Liderpan**: pão brioche R$ 11,90 o pacote com 6
- **Riberfoods**: queijo, molho cheddar, catupiry, picles, maionese bbq,
  sachês de maionese Heinz

As receitas são um ponto de partida, montadas com as porções conhecidas
(Gran = 2×150 g, Smash = 90 g, demais = 150 g). Para ajustar um lanche, basta
editar as quantidades no dicionário `LANCHES` no arquivo
`calculadora_custos.py` — e para mudar um preço, o dicionário `INGREDIENTES`.

## Tecnologias

Python 3, apenas a biblioteca padrão. Estruturas usadas: dicionários,
funções, laços, entrada de dados e formatação de texto.

Feito por Beatriz Ferraz — projeto de portfólio.
