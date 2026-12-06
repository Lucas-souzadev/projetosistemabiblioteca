"""Menu principal da biblioteca (interface de terminal).

Cada opcao do menu e tratada por uma funcao propria (``_opcao_*``) e a
escolha do usuario e despachada pelo dicionario ``OPCOES``.
"""
from datetime import datetime

import emprestimos
import livros
import relatorios
import storage
import usuarios

FORMATO_DATA = "%d/%m/%Y"


def menu():
    """Mostra o menu e devolve o texto digitado pelo usuario."""
    print()
    print("1 - Cadastrar livro")
    print("2 - Buscar livro por titulo")
    print("3 - Cadastrar usuario")
    print("4 - Emprestar livro")
    print("5 - Devolver livro")
    print("6 - Resumo")
    print("7 - Buscar emprestimos por periodo")
    print("0 - Sair")
    return input("Opcao: ")


def _ler_data(prompt):
    """Le uma data no formato dd/mm/aaaa. Levanta ValueError se for invalida."""
    return datetime.strptime(input(prompt), FORMATO_DATA).date()


def _opcao_cadastrar_livro():
    titulo = input("Titulo: ")
    autor = input("Autor: ")
    ano = int(input("Ano: "))
    copias = int(input("Copias: "))
    livro = livros.cadastrar_livro(titulo, autor, ano, copias)
    print("Livro cadastrado com id", livro["id"])


def _opcao_buscar_livro():
    termo = input("Titulo (ou parte): ")
    achados = livros.buscar_por_titulo(termo)
    if len(achados) == 0:
        print("Nenhum livro encontrado")
    for livro in achados:
        print(livro["id"], livro["titulo"], "-", livro["autor"],
              "(", livro["disponiveis"], "/", livro["copias"], ")")


def _opcao_cadastrar_usuario():
    nome = input("Nome: ")
    email = input("Email: ")
    try:
        usuario = usuarios.cadastrar_usuario(nome, email)
        print("Usuario cadastrado com id", usuario["id"])
    except ValueError as erro:
        print("Erro:", erro)


def _opcao_emprestar():
    usuario_id = int(input("Id do usuario: "))
    livro_id = int(input("Id do livro: "))
    try:
        emp = emprestimos.emprestar(usuario_id, livro_id)
        print("Emprestimo", emp["id"], "devolver ate",
              emp["data_prevista"].strftime(FORMATO_DATA))
    except ValueError as erro:
        print("Erro:", erro)


def _opcao_devolver():
    emprestimo_id = int(input("Id do emprestimo: "))
    try:
        multa = emprestimos.devolver(emprestimo_id)
        if multa > 0:
            print("Multa: R$ %.2f" % multa)
        else:
            print("Devolvido sem multa")
    except ValueError as erro:
        print("Erro:", erro)


def _opcao_resumo():
    relatorios.imprimir_resumo()


def _imprimir_emprestimo(emp):
    usuario = usuarios.buscar_por_id(emp["usuario_id"])
    livro = livros.buscar_por_id(emp["livro_id"])
    print("ID:", emp["id"])
    print("Usuario:", usuario["nome"])
    print("Livro:", livro["titulo"])
    print("Data do emprestimo:", emp["data_emprestimo"].strftime(FORMATO_DATA))
    print("Devolver ate:", emp["data_prevista"].strftime(FORMATO_DATA))


def _opcao_buscar_por_periodo():
    try:
        data_inicio = _ler_data("Data inicial (dd/mm/aaaa): ")
        data_fim = _ler_data("Data final (dd/mm/aaaa): ")
        resultado = emprestimos.buscar_emprestimos_por_periodo(
            data_inicio, data_fim
        )
        if not resultado:
            print("Nenhum emprestimo encontrado nesse periodo")
        for emp in resultado:
            _imprimir_emprestimo(emp)
    except ValueError as erro:
        print("Erro:", erro)


OPCOES = {
    "1": _opcao_cadastrar_livro,
    "2": _opcao_buscar_livro,
    "3": _opcao_cadastrar_usuario,
    "4": _opcao_emprestar,
    "5": _opcao_devolver,
    "6": _opcao_resumo,
    "7": _opcao_buscar_por_periodo,
}


def main():
    """Carrega os dados, roda o laco do menu e salva ao sair."""
    storage.carregar()
    while True:
        escolha = menu()
        if escolha == "0":
            storage.salvar()
            break
        acao = OPCOES.get(escolha)
        if acao is None:
            print("Opcao invalida")
        else:
            acao()


if __name__ == "__main__":
    main()
