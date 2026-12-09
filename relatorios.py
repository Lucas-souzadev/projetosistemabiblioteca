"""Relatorios e indicadores do acervo e dos emprestimos."""
import os, sys
from datetime import datetime

import livros
import emprestimos


def total_exemplares():
    """Soma o numero de copias de todos os livros do acervo."""
    return sum(l["copias"] for l in livros.LIVROS)


def exemplares_disponiveis():
    """Soma as copias que estao disponiveis para emprestimo."""
    return sum(l["disponiveis"] for l in livros.LIVROS)


def emprestimos_ativos():
    """Conta os emprestimos que ainda nao foram devolvidos."""
    return sum(1 for e in emprestimos.EMPRESTIMOS if e["devolvido_em"] is None)


def emprestimos_encerrados():
    """Conta os emprestimos ja devolvidos."""
    return len(emprestimos.EMPRESTIMOS) - emprestimos_ativos()


def livros_atrasados(hoje=None):
    """Lista os emprestimos nao devolvidos cujo prazo ja venceu.

    ``hoje`` (date) e opcional; por padrao usa a data atual (UTC).
    """
    if hoje is None:
        hoje = datetime.utcnow().date()
    lista = []
    for e in emprestimos.EMPRESTIMOS:
        if e["devolvido_em"] is None and e["data_prevista"] < hoje:
            lista.append(e)
    return lista


def livros_mais_emprestados(top=3):
    """Devolve ate ``top`` pares (titulo, quantidade de emprestimos)."""
    contagem = {}
    for e in emprestimos.EMPRESTIMOS:
        contagem[e["livro_id"]] = contagem.get(e["livro_id"], 0) + 1
    ordenado = sorted(contagem.items(), key=lambda x: x[1])
    resultado = []
    for livro_id, qtd in ordenado[:top]:
        l = livros.buscar_por_id(livro_id)
        resultado.append((l["titulo"], qtd))
    return resultado


def taxa_ocupacao():
    """Percentual do acervo que esta emprestado (0.0 se nao ha livros)."""
    total = total_exemplares()
    disp = exemplares_disponiveis()

    if total == 0:
        return 0.0

    return (total - disp) / total * 100


def imprimir_resumo():
    """Imprime no terminal o resumo geral da biblioteca."""
    print("===== RESUMO DA BIBLIOTECA =====")
    print("Total de exemplares:", total_exemplares())
    print("Disponiveis:", exemplares_disponiveis())
    print("Emprestimos ativos:", emprestimos_ativos())
    print("Emprestimos encerrados:", emprestimos_encerrados())
    atrasados = livros_atrasados()
    print("Atrasados:", len(atrasados))
    for e in atrasados:
        l = livros.buscar_por_id(e["livro_id"])
        print("  -", l["titulo"], "(previsto para",
              e["data_prevista"].strftime("%d/%m/%Y") + ")")
    print("Mais emprestados:")
    for titulo, qtd in livros_mais_emprestados():
        print("  -", titulo, qtd)
    print("Ocupacao: %.1f%%" % taxa_ocupacao())
