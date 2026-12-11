#!/usr/bin/env python3
"""
Calculadora de custos - Duo Burger
===================================
Calcula o custo, o lucro e a margem de cada lanche usando os precos
reais dos fornecedores (City Prime, Liderpan e Riberfoods).

Como funciona:
1. Cada ingrediente tem um preco por unidade (kg, fatia, sache...).
2. Cada lanche tem uma receita: a quantidade de cada ingrediente.
3. O programa soma o custo da receita, tira a comissao do iFood (23%)
   do preco de venda e mostra o lucro e a margem.

Feito por Beatriz Ferraz - projeto de portfolio em Python.
Para rodar: python3 calculadora_custos.py
"""

# ---------------------------------------------------------------------------
# Precos dos ingredientes (valores reais dos fornecedores, nov/2026)
# ---------------------------------------------------------------------------
INGREDIENTES = {
    # City Prime: blend R$ 36,90/kg e bacon R$ 35,90/kg
    "blend": {"unidade": "g", "preco": 36.90 / 1000},
    "bacon": {"unidade": "g", "preco": 35.90 / 1000},
    # Liderpan: pao brioche R$ 11,90 o pacote com 6 = R$ 1,98 cada
    "pao_brioche": {"unidade": "un", "preco": 11.90 / 6},
    # Riberfoods: fatia de queijo Vigor ~R$ 0,84; molho cheddar R$ 35,38/kg;
    # catupiry R$ 44,66/kg; picles R$ 50,25/kg; maionese bbq R$ 18,39/kg
    "queijo": {"unidade": "fatia", "preco": 0.84},
    "cheddar": {"unidade": "g", "preco": 35.38 / 1000},
    "catupiry": {"unidade": "g", "preco": 44.66 / 1000},
    "picles": {"unidade": "g", "preco": 50.25 / 1000},
    "maionese_bbq": {"unidade": "g", "preco": 18.39 / 1000},
    # Heinz: sache de maionese R$ 25,99 a caixa com 144 = R$ 0,18 cada
    "sache_maionese": {"unidade": "un", "preco": 25.99 / 144},
    # Embalagem por pedido (sacola kraft + papel): estimativa de R$ 2,50
    "embalagem": {"unidade": "pedido", "preco": 2.50},
}

# Comissao do plano iFood delivery: 23% sobre o preco de venda.
COMISSAO_IFOOD = 0.23

# ---------------------------------------------------------------------------
# Receitas dos lanches
# ---------------------------------------------------------------------------
# ATENCAO: receitas iniciais, montadas com as porcoes conhecidas
# (Gran = 2x150 g, Smash = 90 g, demais = 150 g) e os itens padrao.
# Conferir com a cozinha e ajustar as quantidades aqui.
LANCHES = {
    "Gran Duo": {
        "preco_ifood": 49.99, "preco_whatsapp": 45.99,
        "ingredientes": {"blend": 300, "pao_brioche": 1, "queijo": 2,
                         "sache_maionese": 2, "embalagem": 1},
    },
    "Gran Salad": {
        "preco_ifood": 49.99, "preco_whatsapp": 45.99,
        "ingredientes": {"blend": 300, "pao_brioche": 1, "queijo": 2,
                         "sache_maionese": 2, "embalagem": 1},
    },
    "Gran Pickles": {
        "preco_ifood": 49.99, "preco_whatsapp": 45.99,
        "ingredientes": {"blend": 300, "pao_brioche": 1, "queijo": 2,
                         "picles": 15, "sache_maionese": 2, "embalagem": 1},
    },
    "Angus Prime": {
        "preco_ifood": 41.90, "preco_whatsapp": 39.90,
        "ingredientes": {"blend": 150, "pao_brioche": 1, "queijo": 1,
                         "sache_maionese": 2, "embalagem": 1},
    },
    "Biquinho Melt": {
        "preco_ifood": 44.90, "preco_whatsapp": 38.90,
        "ingredientes": {"blend": 150, "pao_brioche": 1, "queijo": 1,
                         "cheddar": 30, "sache_maionese": 2, "embalagem": 1},
    },
    "Catu Bacon": {
        "preco_ifood": 44.90, "preco_whatsapp": 37.99,
        "ingredientes": {"blend": 150, "pao_brioche": 1, "queijo": 1,
                         "catupiry": 30, "bacon": 30,
                         "sache_maionese": 2, "embalagem": 1},
    },
    "Cheese Burger": {
        "preco_ifood": 33.90, "preco_whatsapp": 29.99,
        "ingredientes": {"blend": 150, "pao_brioche": 1, "queijo": 1,
                         "sache_maionese": 2, "embalagem": 1},
    },
    "Onion Bbq": {
        "preco_ifood": 45.99, "preco_whatsapp": 39.99,
        "ingredientes": {"blend": 150, "pao_brioche": 1, "queijo": 1,
                         "maionese_bbq": 30, "sache_maionese": 2,
                         "embalagem": 1},
    },
    "Salad Classic": {
        "preco_ifood": 41.99, "preco_whatsapp": 37.99,
        "ingredientes": {"blend": 150, "pao_brioche": 1, "queijo": 1,
                         "sache_maionese": 2, "embalagem": 1},
    },
    "Smash Bacon": {
        "preco_ifood": 37.90, "preco_whatsapp": 31.99,
        "ingredientes": {"blend": 90, "pao_brioche": 1, "queijo": 1,
                         "bacon": 30, "sache_maionese": 2, "embalagem": 1},
    },
    "Smash Duo": {
        "preco_ifood": 39.90, "preco_whatsapp": 34.90,
        "ingredientes": {"blend": 180, "pao_brioche": 1, "queijo": 2,
                         "sache_maionese": 2, "embalagem": 1},
    },
    "Smash Salad": {
        "preco_ifood": 37.90, "preco_whatsapp": 31.99,
        "ingredientes": {"blend": 90, "pao_brioche": 1, "queijo": 1,
                         "sache_maionese": 2, "embalagem": 1},
    },
}


def reais(valor):
    """Formata um numero como moeda brasileira: R$ 12,34."""
    return f"R$ {valor:.2f}".replace(".", ",")


def custo_lanche(nome):
    """Soma o custo de todos os ingredientes da receita do lanche."""
    total = 0.0
    for ingrediente, quantidade in LANCHES[nome]["ingredientes"].items():
        total += INGREDIENTES[ingrediente]["preco"] * quantidade
    return total


def lucro(preco, custo, comissao=0.0):
    """Lucro = preco menos comissao menos custo."""
    return preco * (1 - comissao) - custo


def mostrar_tabela():
    """Mostra a tabela com custo, lucro e margem de todos os lanches."""
    print()
    print(f"{'Lanche':<14} {'Custo':>9} {'Preco iFood':>12} "
          f"{'Lucro iFood':>12} {'Margem':>7} {'Lucro WhatsApp':>15}")
    print("-" * 72)
    for nome, dados in LANCHES.items():
        custo = custo_lanche(nome)
        lucro_ifood = lucro(dados["preco_ifood"], custo, COMISSAO_IFOOD)
        lucro_whats = lucro(dados["preco_whatsapp"], custo)
        margem = lucro_ifood / dados["preco_ifood"] * 100
        print(f"{nome:<14} {reais(custo):>9} {reais(dados['preco_ifood']):>12} "
              f"{reais(lucro_ifood):>12} {margem:>6.1f}% {reais(lucro_whats):>15}")
    print("-" * 72)
    print("Margem = lucro no iFood dividido pelo preco no iFood.")
    print("No WhatsApp nao tem comissao, por isso o lucro e maior.")


def calcular_venda():
    """Calcula o lucro de uma venda: escolhe o lanche, o canal e a quantidade."""
    nomes = list(LANCHES)
    print()
    for i, nome in enumerate(nomes, 1):
        print(f"{i}. {nome}")
    try:
        escolha = int(input("\nNumero do lanche: "))
        nome = nomes[escolha - 1]
        canal = input("Canal (1 = iFood, 2 = WhatsApp): ").strip()
        quantidade = int(input("Quantidade vendida: "))
    except (ValueError, IndexError):
        print("Entrada invalida. Tente de novo.")
        return

    dados = LANCHES[nome]
    if canal == "1":
        preco = dados["preco_ifood"]
        comissao = COMISSAO_IFOOD
        canal_nome = "iFood"
    else:
        preco = dados["preco_whatsapp"]
        comissao = 0.0
        canal_nome = "WhatsApp"

    custo_unitario = custo_lanche(nome)
    faturamento = preco * quantidade
    valor_comissao = faturamento * comissao
    custo_total = custo_unitario * quantidade
    lucro_total = faturamento - valor_comissao - custo_total

    print()
    print(f"{quantidade}x {nome} ({canal_nome})")
    print(f"Faturamento:        {reais(faturamento)}")
    print(f"Comissao ({comissao * 100:.0f}%):      -{reais(valor_comissao)}")
    print(f"Custo total:        -{reais(custo_total)}")
    print(f"Lucro total:         {reais(lucro_total)}")


def main():
    """Menu principal do programa."""
    print("=" * 40)
    print("  CALCULADORA DE CUSTOS - DUO BURGER")
    print("=" * 40)
    while True:
        print()
        print("1. Ver tabela de custos e lucros")
        print("2. Calcular lucro de uma venda")
        print("3. Sair")
        opcao = input("Escolha uma opcao: ").strip()
        if opcao == "1":
            mostrar_tabela()
        elif opcao == "2":
            calcular_venda()
        elif opcao == "3":
            print("Ate mais!")
            break
        else:
            print("Opcao invalida. Digite 1, 2 ou 3.")


if __name__ == "__main__":
    main()
