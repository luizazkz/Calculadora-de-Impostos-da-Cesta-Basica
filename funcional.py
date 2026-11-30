"""
Semana 3 — Calculadora de impostos com programação funcional

Regras do paradigma (verificadas pelos testes):
- sem `class` (exceto a namedtuple Item);
- sem laços `for`/`while` (compreensões são permitidas);
- nenhuma função altera a lista recebida: todas devolvem valores novos.
"""
from collections import namedtuple

ALIQUOTA_PADRAO = 0.25

ALIQUOTAS = {"cesta_basica": 0.0, "reduzido": 0.10, "padrao": 0.25}

Item = namedtuple("Item", ["nome", "preco", "categoria", "quantidade"], defaults=[1])

def aliquota(categoria):
    if categoria not in ALIQUOTAS:
        raise ValueError(f"Categoria desconhecida: {categoria!r}")
    return ALIQUOTAS[categoria]


def imposto_item(item):
    imposto_unitario = round(item.preco * aliquota(item.categoria), 2)
    return round(imposto_unitario * item.quantidade, 2)


def total_impostos(itens):
    return round(sum(map(imposto_item, itens)), 2)


def total_compra(itens):
    subtotal = sum(item.preco * item.quantidade for item in itens)
    return round(subtotal + total_impostos(itens), 2)


def filtrar_por_categoria(itens, categoria):
    return list(filter(lambda item: item.categoria == categoria, itens))


def ordenar_por_preco(itens, decrescente=False):
    return sorted(itens, key=lambda item: item.preco, reverse=decrescente)


def economia_total(itens):
    imposto_se_fosse_padrao = sum(
        round(item.preco * ALIQUOTA_PADRAO, 2) * item.quantidade for item in itens
    )
    return round(imposto_se_fosse_padrao - total_impostos(itens), 2)


# ---------- Semana 4 — Funções de ordem superior ----------


def criar_calculadora(aliquota_padrao):

    if aliquota_padrao < 0:
        raise ValueError("A alíquota padrão não pode ser negativa.")

    tabela = {
        "cesta_basica": 0.0,
        "reduzido": 0.4 * aliquota_padrao,
        "padrao": aliquota_padrao,
    }

    def calcular(item):
        if item.categoria not in tabela:
            raise ValueError(f"Categoria desconhecida: {item.categoria!r}")
        imposto_unitario = round(item.preco * tabela[item.categoria], 2)
        return round(imposto_unitario * item.quantidade, 2)

    return calcular

def compor(*funcoes):
    
    from functools import reduce

    return lambda x: reduce(lambda acumulado, f: f(acumulado), reversed(funcoes), x)


def gerar_relatorio(itens):
    return {
        "por_categoria": {
            categoria: total_compra(filtrar_por_categoria(itens, categoria))
            for categoria in ALIQUOTAS
        },
        "total_impostos": total_impostos(itens),
        "total": total_compra(itens),
        "economia": economia_total(itens),
    }
