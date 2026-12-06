"""Emprestimos, devolucoes e calculo de multas por atraso."""
from datetime import date, timedelta

import livros
import usuarios

EMPRESTIMOS = []

PRAZO_DIAS = 14
LIMITE_EMPRESTIMOS = 3
MULTA_POR_DIA = 0.5


def emprestimos_ativos_do_usuario(usuario_id):
    """Lista os emprestimos ainda nao devolvidos de um usuario."""
    return [e for e in EMPRESTIMOS
            if e["usuario_id"] == usuario_id and e["devolvido_em"] is None]

def buscar_emprestimos_por_periodo(data_inicio, data_fim):
    """Lista os emprestimos feitos entre as duas datas (inclusive).

    Levanta ValueError se ``data_inicio`` for maior que ``data_fim``.
    """
    if data_inicio > data_fim:
        raise ValueError("A data inicial nao pode ser maior que a data final")

    return [
        e for e in EMPRESTIMOS
        if data_inicio <= e["data_emprestimo"] <= data_fim
    ]

def emprestar(usuario_id, livro_id, data=None):
    """Registra um emprestimo e o devolve como dicionario.

    ``data`` (date) e opcional; por padrao e hoje. O prazo e de
    PRAZO_DIAS dias. Levanta ValueError se o usuario ou o livro nao
    existirem, se nao houver copia disponivel ou se o usuario ja estiver
    no limite de emprestimos.
    """
    if data is None:
        data = date.today()
    u = usuarios.buscar_por_id(usuario_id)
    if u is None:
        raise ValueError("Usuario nao encontrado")
    l = livros.buscar_por_id(livro_id)
    if l is None:
        raise ValueError("Livro nao encontrado")

    if l["disponiveis"] <= 0:
        raise ValueError("Livro indisponivel para emprestimo")

    if len(emprestimos_ativos_do_usuario(usuario_id)) >= LIMITE_EMPRESTIMOS:
        raise ValueError("Limite de emprestimos atingido")
    l["disponiveis"] = l["disponiveis"] - 1
    novo_id = max([e["id"] for e in EMPRESTIMOS], default=0) + 1
    emp = {
        "id": novo_id,
        "usuario_id": usuario_id,
        "livro_id": livro_id,
        "data_emprestimo": data,
        "data_prevista": data + timedelta(days=PRAZO_DIAS),
        "devolvido_em": None,
    }
    EMPRESTIMOS.append(emp)
    return emp


def calcular_multa(emp, data_devolucao):
    """Calcula a multa (R$) de um emprestimo devolvido na data informada.

    Devolucao dentro do prazo nao paga multa.
    """
    if data_devolucao > emp["data_prevista"]:
        dias = (data_devolucao - emp["data_prevista"]).days + 1
        return dias * MULTA_POR_DIA
    return 0.0


def devolver(emprestimo_id, data=None):
    """Registra a devolucao e devolve o valor da multa (0.0 se nao houver).

    Levanta ValueError se o emprestimo nao existir ou ja foi devolvido.
    """
    if data is None:
        data = date.today()
    for e in EMPRESTIMOS:
        if e["id"] == emprestimo_id:
            if e["devolvido_em"] is not None:
                raise ValueError("Emprestimo ja devolvido")
            e["devolvido_em"] = data
            l = livros.buscar_por_id(e["livro_id"])
            if l is not None:
                l["disponiveis"] += 1
                
            return calcular_multa(e, data)
        
    raise ValueError("Emprestimo nao encontrado")
