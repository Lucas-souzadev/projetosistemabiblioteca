"""Teste de caracterizacao do resumo impresso no terminal.

Fixa a saida atual de ``relatorios.imprimir_resumo`` para garantir que
refatoracoes nao mudem o comportamento visivel ao usuario.
"""
from datetime import date

import emprestimos
import livros
import relatorios
import usuarios


def test_imprimir_resumo_mantem_formato(capsys):
    livros.LIVROS.clear()
    usuarios.USUARIOS.clear()
    emprestimos.EMPRESTIMOS.clear()
    livros.cadastrar_livro("Dom Casmurro", "Machado", 1899, 2)
    usuarios.cadastrar_usuario("Ana", "ana@x.com")
    emprestimos.emprestar(1, 1, date(2020, 1, 1))
    emprestimos.emprestar(1, 1, date(2020, 1, 2))
    emprestimos.devolver(2, date(2020, 2, 1))

    relatorios.imprimir_resumo()

    assert capsys.readouterr().out == (
        "===== RESUMO DA BIBLIOTECA =====\n"
        "Total de exemplares: 2\n"
        "Disponiveis: 1\n"
        "Emprestimos ativos: 1\n"
        "Emprestimos encerrados: 1\n"
        "Atrasados: 1\n"
        "  - Dom Casmurro (previsto para 15/01/2020)\n"
        "Mais emprestados:\n"
        "  - Dom Casmurro 2\n"
        "Ocupacao: 50.0%\n"
    )
