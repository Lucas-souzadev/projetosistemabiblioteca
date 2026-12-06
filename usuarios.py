"""Cadastro de usuarios (dados mantidos na lista global USUARIOS)."""
import re

USUARIOS = []


def cadastrar_usuario(nome, email):
    """Cadastra um usuario e o devolve como dicionario.

    Levanta ValueError se o nome for vazio ou tiver numeros, ou se o
    email nao tiver um formato valido.
    """
    if not nome.strip():
        raise ValueError("Nome obrigatorio")
    if any(caractere.isdigit() for caractere in nome):
        raise ValueError("O nome do usuario nao pode conter numeros")
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        raise ValueError("Email invalido")

    novo_id = max([u["id"] for u in USUARIOS], default=0) + 1
    usuario = {"id": novo_id, "nome": nome, "email": email}
    USUARIOS.append(usuario)
    return usuario


def buscar_por_id(usuario_id):
    """Devolve o usuario com o id informado, ou None se nao existir."""
    for u in USUARIOS:
        if u["id"] == usuario_id:
            return u
    return None


def listar_usuarios():
    """Devolve uma copia da lista de usuarios cadastrados."""
    return list(USUARIOS)
