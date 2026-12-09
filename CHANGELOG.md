# Changelog

Todas as mudanças relevantes do projeto ficam registradas aqui.

## [Não lançado]

### Refatoração (manutenção preventiva — sem mudar o comportamento)

- `main.py`: a função `main()` com a cadeia de `if/elif` foi dividida em uma função por opção do menu, despachadas pelo dicionário `OPCOES`. Leitura de datas extraída para `_ler_data()` e impressão de empréstimo para `_imprimir_emprestimo()`.
- `relatorios.py`: contagens repetidas viraram funções reutilizáveis (`total_exemplares`, `exemplares_disponiveis`, `emprestimos_ativos`, `emprestimos_encerrados`). `imprimir_resumo()` e `taxa_ocupacao()` passaram a usá-las.
- `web.py`: `_resumo()` reaproveita as funções de `relatorios.py` em vez de repetir os mesmos cálculos.

### Documentação

- Docstrings em todos os módulos e funções públicas (`livros`, `usuarios`, `emprestimos`, `relatorios`, `storage`, `main`).
- README atualizado: seção de testes, contribuição e estrutura do projeto (antes dizia que não havia testes).
- Criado este CHANGELOG.

### Testes

- Novo `tests/test_resumo_terminal.py`: teste de caracterização que fixa a saída de `imprimir_resumo()` e protege a refatoração.
