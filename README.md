# Sistema de Biblioteca

Sistema simples de biblioteca em Python, usado como base do projeto final de Teste e Manutenção de Software.

## O que o sistema faz

- Cadastra livros (com número de cópias) e busca por título.
- Cadastra usuários.
- Registra empréstimos (prazo de 14 dias, limite por usuário) e devoluções, com multa por atraso.
- Gera um resumo com livros atrasados, mais emprestados e taxa de ocupação do acervo.
- Valida os cadastros: autor e nome de usuário não aceitam números, o ano do livro deve ser maior que zero e o e-mail precisa ter formato válido.
- Busca empréstimos por período (somente pelo menu do terminal, opção 7).

## Estrutura

- `livros.py`: cadastro e busca de livros
- `usuarios.py`: cadastro de usuários
- `emprestimos.py`: empréstimos, devoluções e multas
- `relatorios.py`: relatórios e indicadores (também usados pelo resumo da API)
- `storage.py`: salva e carrega os dados em JSON
- `main.py`: menu principal (terminal), com uma função por opção do menu
- `web.py`: servidor web com API JSON e interface no navegador
- `static/`: front-end (HTML, CSS e JavaScript puro)
- `tests/`: testes automatizados com PyTest
- `docs/qa/`: plano de testes, casos de teste e registro de bugs

## Como executar

Requer Python 3.10 ou superior. Não há dependências externas.

Pelo terminal:

```bash
python main.py
```

Pelo navegador:

```bash
python web.py          # abre em http://localhost:8000
python web.py 8080     # porta personalizada
```

Na interface web os dados são gravados em `dados/` após cada alteração.

### API

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/livros?q=termo` | Lista livros (filtra por título se `q` for informado) |
| POST | `/api/livros` | Cadastra livro `{titulo, autor, ano, copias}` |
| DELETE | `/api/livros/<id>` | Remove livro |
| GET | `/api/usuarios` | Lista usuários |
| POST | `/api/usuarios` | Cadastra usuário `{nome, email}` |
| GET | `/api/emprestimos` | Lista empréstimos |
| POST | `/api/emprestimos` | Empresta `{usuario_id, livro_id}` |
| POST | `/api/emprestimos/<id>/devolucao` | Devolve e retorna `{multa}` |
| GET | `/api/resumo` | Totais, atrasados, mais emprestados e ocupação |

## Testes

Instale as dependências de teste e rode a suíte com cobertura:

```bash
pip install pytest pytest-cov
pytest --cov
```

Os testes ficam em `tests/` (um arquivo por módulo, mais um teste de caracterização do resumo impresso no terminal). A suíte roda automaticamente no GitHub Actions a cada push e pull request (`.github/workflows/tests.yml`).

## Contribuindo

O fluxo de branches, commits e pull requests está descrito em [CONTRIBUTING.md](CONTRIBUTING.md). O plano de testes e o registro de bugs estão em `docs/qa/`. As mudanças de cada versão estão no [CHANGELOG.md](CHANGELOG.md).

## Observações

Os dados ficam em memória enquanto o programa roda. No terminal são gravados em `dados/` ao sair; na interface web, após cada alteração.
