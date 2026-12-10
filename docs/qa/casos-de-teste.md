# Casos de Teste — Sistema Biblioteca

## 1. Apresentação

Este documento reúne os casos de teste realizados no Sistema Biblioteca, com o objetivo de verificar o funcionamento das funcionalidades disponíveis, identificar comportamentos incorretos e avaliar se os resultados apresentados correspondem aos resultados esperados.

## 2. Identificação dos Casos de Teste

Os testes serão identificados por códigos sequenciais, de CT-01 até CT-08.

Cada caso de teste apresenta sua funcionalidade, objetivo, dados utilizados, passos para execução, resultado esperado, resultado obtido e status.

## 3. Casos de Teste

### CT-01 — Verificar validação de números no campo Autor

**Funcionalidade:** Cadastro de livros — campo Autor.

**Objetivo:** Verificar se o campo Autor impede a inserção de números no nome do autor.

**Tipo:** Negativo.

**Pré-condições:** Estar na página de cadastro de livros.

**Dados utilizados:** Nome do autor: Machado123.

**Passos para execução:**
1. Acessar a página de cadastro de livros.
2. Inserir um nome contendo números no campo Autor.
3. Preencher os demais campos obrigatórios.
4. Tentar cadastrar o livro.

**Resultado esperado:** O sistema deve impedir o cadastro quando o campo Autor apresentar números.

**Resultado obtido:** O sistema impede o cadastro de nomes de autores contendo números.

**Status:** Aprovado.

**Bug relacionado:** Não se aplica — validação aprovada.

---

### CT-02 — Inserir valores numéricos inválidos no campo Ano

**Funcionalidade:** Cadastro de livros — campo Ano.

**Objetivo:** Verificar se o campo Ano valida corretamente os valores numéricos informados durante o cadastro de livros.

**Tipo:** Negativo.

**Pré-condições:** Estar na página de cadastro de livros.

**Dados utilizados:**
- Ano negativo: -2020.
- Ano zero: 0.

**Passos para execução:**
1. Acessar a página de cadastro de livros.
2. Preencher os campos obrigatórios do cadastro.
3. Inserir um valor negativo ou zero no campo Ano.
4. Tentar cadastrar o livro.
5. Repetir o procedimento com o outro valor.

**Resultado esperado:** O sistema deve impedir o cadastro quando o ano informado for negativo ou igual a zero.

**Resultado obtido:** O sistema rejeita os valores negativos e zero, impedindo o cadastro com esses dados.

**Status:** Aprovado após correção.

**Bug relacionado:** BUG-01.

---

### CT-03 — Inserir números no campo Nome

**Funcionalidade:** Cadastro de usuários — campo Nome.

**Objetivo:** Verificar se o campo Nome impede a inserção de números durante o cadastro de usuários.

**Tipo:** Negativo.

**Pré-condições:** Estar na página de cadastro de usuários.

**Dados utilizados:**
- Nome contendo números: 666denilson.
- Nome contendo somente números: 2008.

**Passos para execução:**
1. Acessar a página de cadastro de usuários.
2. Inserir números no campo Nome.
3. Preencher os demais campos obrigatórios.
4. Tentar concluir o cadastro.

**Resultado esperado:** O sistema deve impedir o cadastro de nomes que contenham números.

**Resultado obtido:** O sistema impede o cadastro de usuários com números no campo Nome.

**Status:** Aprovado.

**Bug relacionado:** Não se aplica — validação aprovada.

---

### CT-04 — Cadastrar usuário com e-mail inválido

**Funcionalidade:** Cadastro de usuários — campo E-mail.

**Objetivo:** Verificar se o sistema valida corretamente o formato do endereço de e-mail informado.

**Tipo:** Negativo.

**Pré-condições:** Estar na página de cadastro de usuários.

**Dados utilizados:**
- usuario@gmail
- @gmail.com
- usuario@
- usuario gmail.com

**Passos para execução:**
1. Acessar a página de cadastro de usuários.
2. Preencher os campos obrigatórios.
3. Inserir um dos formatos de e-mail inválidos.
4. Tentar concluir o cadastro.
5. Repetir o procedimento com os demais formatos.

**Resultado esperado:** O sistema deve rejeitar endereços de e-mail com formatos inválidos e apresentar uma mensagem de validação.

**Resultado obtido:** O sistema rejeita os formatos de e-mail inválidos utilizados nos testes.

**Status:** Aprovado após correção.

**Bug relacionado:** BUG-02.

---

### CT-05 — Realizar empréstimo acima do estoque disponível

**Funcionalidade:** Empréstimos — controle de estoque.

**Objetivo:** Verificar se o sistema impede a realização de empréstimos quando a quantidade solicitada ultrapassa o estoque disponível.

**Tipo:** Negativo.

**Pré-condições:** Ter um livro cadastrado com apenas um exemplar disponível.

**Dados utilizados:** Livro com estoque de 1 exemplar.

**Passos para execução:**
1. Acessar a área de empréstimos.
2. Selecionar um livro com apenas um exemplar disponível.
3. Realizar o primeiro empréstimo.
4. Tentar realizar um segundo empréstimo do mesmo livro.
5. Verificar a quantidade disponível no estoque.

**Resultado esperado:** O sistema deve impedir o segundo empréstimo, pois não existem exemplares disponíveis.

**Resultado obtido:** O sistema impede a realização de empréstimos quando não há exemplares disponíveis no estoque.

**Status:** Aprovado após correção.

**Bug relacionado:** BUG-03.

---

### CT-06 — Verificar atualização do estoque após devolução

**Funcionalidade:** Devoluções — controle de estoque.

**Objetivo:** Verificar se a quantidade disponível de livros é atualizada corretamente após a realização de uma devolução.

**Tipo:** Positivo.

**Pré-condições:** Possuir um livro cadastrado e um empréstimo registrado.

**Dados utilizados:** Livro emprestado com quantidade disponível reduzida.

**Passos para execução:**
1. Acessar a área de empréstimos.
2. Registrar um empréstimo de determinado livro.
3. Acessar a área de devoluções.
4. Realizar a devolução do livro.
5. Consultar novamente a quantidade disponível no estoque.

**Resultado esperado:** Após a devolução, o sistema deve acrescentar o exemplar devolvido à quantidade disponível.

**Resultado obtido:** O sistema restaura corretamente a quantidade disponível após a devolução.

**Status:** Aprovado após correção.

**Bug relacionado:** BUG-04.

---

### CT-07 — Verificar filtro de empréstimos por período

**Funcionalidade:** Filtro de empréstimos por período — terminal.

**Objetivo:** Verificar se o sistema apresenta corretamente os empréstimos realizados dentro do intervalo de datas informado.

**Tipo:** Positivo.

**Pré-condições:** Possuir empréstimos cadastrados com datas diferentes e acesso ao terminal do sistema.

**Dados utilizados:**
- Data inicial: 01/12/2026.
- Data final: 10/12/2026.
- Empréstimos registrados dentro e fora do período informado.

**Passos para execução:**
1. Acessar o terminal do sistema.
2. Acessar a funcionalidade de consulta de empréstimos.
3. Informar a data inicial e a data final.
4. Aplicar o filtro.
5. Verificar os empréstimos apresentados.

**Resultado esperado:** O sistema deve apresentar somente os empréstimos pertencentes ao período informado, respeitando as datas inicial e final.

**Resultado obtido:** O sistema apresenta corretamente os empréstimos correspondentes ao período informado pelo usuário no terminal.

**Status:** Aprovado.

**Bug relacionado:** Não se aplica — teste de funcionalidade.

---

### CT-08 — Verificar validação de período com datas invertidas

**Funcionalidade:** Validação do filtro de empréstimos por período — terminal.

**Objetivo:** Verificar se o sistema identifica e trata corretamente a seleção de um período em que a data inicial é posterior à data final.

**Tipo:** Negativo.

**Pré-condições:** Sistema disponível e acesso ao terminal.

**Dados utilizados:**
- Data inicial: 10/12/2026.
- Data final: 01/12/2026.

**Passos para execução:**
1. Acessar o terminal do sistema.
2. Acessar a funcionalidade de consulta de empréstimos.
3. Informar uma data inicial posterior à data final.
4. Aplicar o filtro.
5. Observar o comportamento apresentado pelo sistema.

**Resultado esperado:** O sistema deve identificar que o intervalo informado é inválido e impedir a aplicação do filtro, apresentando o tratamento adequado para essa situação.

**Resultado obtido:** O sistema identifica o período inválido e trata corretamente a tentativa de aplicação do filtro.

**Status:** Aprovado.

**Bug relacionado:** Não se aplica — teste de validação.