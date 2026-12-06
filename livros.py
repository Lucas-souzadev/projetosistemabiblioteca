"""Cadastro e busca de livros (dados mantidos na lista global LIVROS)."""
LIVROS = []


def cadastrar_livro(titulo, autor, ano, copias=1):
    """Cadastra um livro e o devolve como dicionario.

    Todas as copias comecam disponiveis. Levanta ValueError se o autor
    tiver numeros ou se o ano for menor ou igual a zero.
    """
    if any(caractere.isdigit() for caractere in autor):
        raise ValueError("O nome do autor nao pode conter numeros")

    if ano <= 0:
        raise ValueError("O ano de publicacao deve ser maior que zero")

    novo_id = max([l["id"] for l in LIVROS], default=0) + 1
    livro = {
        "id": novo_id,
        "titulo": titulo,
        "autor": autor,
        "ano": ano,
        "copias": copias,
        "disponiveis": copias,
    }
    LIVROS.append(livro)
    return livro    


def buscar_por_id(livro_id):
    """Devolve o livro com o id informado, ou None se nao existir."""
    for l in LIVROS:
        if l["id"] == livro_id:
            return l
    return None


def buscar_por_titulo(termo):
    """Devolve os livros cujo titulo contem ``termo`` (diferencia maiusculas)."""
    resultado = []
    for l in LIVROS:
        if termo in l["titulo"]:
            resultado.append(l)
    return resultado


def listar_livros():
    """Devolve uma copia da lista de livros cadastrados."""
    return list(LIVROS)


def remover_livro(livro_id):
    """Remove o livro do acervo. Levanta ValueError se nao existir."""
    livro = buscar_por_id(livro_id)
    if livro is None:
        raise ValueError("Livro nao encontrado")
    LIVROS.remove(livro)
