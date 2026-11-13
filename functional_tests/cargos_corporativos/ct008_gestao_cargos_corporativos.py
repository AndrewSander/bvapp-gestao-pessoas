"""
CT008 — Manutenção de cargos corporativos: cadastrar, consultar e atualizar
Autor: Andrew Sander Felix de Aragão Pinheiro
Objetivo: Verificar o cadastro, a consulta e a atualização de cargos
          corporativos e suas validações obrigatórias.
Requisito relacionado: RF004 — Gestão de cargos corporativos.
Ator: Administrador do sistema ou Gestor.
Pré-condições: Ator autenticado; cargo de teste ainda não cadastrado.

DADOS DE TESTE
- Cargo A: nome "Analista de Operações" e descrição "Analisa as operações".
- Atualização: nome "Analista de Operações Sênior" e descrição
  "Analisa e acompanha as operações".
- Cargo existente para duplicidade: "Supervisor".

[FP] FLUXO PRINCIPAL
1. O ator acessa o cadastro, informa nome e descrição do Cargo A e confirma.
   Esperado: o sistema cadastra o cargo com status inicial ativo.
2. O ator pesquisa o Cargo A pelo nome e abre seu cadastro.
   Esperado: o sistema localiza e apresenta nome, descrição e status ativo.
3. O ator altera nome e descrição para os valores de atualização e salva.
   Esperado: o sistema valida e mantém os novos dados.
4. O ator pesquisa pelo nome atualizado.
   Esperado: o sistema localiza o cargo e apresenta os dados atualizados.

[FA1] NOME AUSENTE
- No passo 1 ou 3, deixar o nome vazio e confirmar.
- Esperado: o sistema rejeita a operação.

[FA2] DESCRIÇÃO AUSENTE
- No passo 1 ou 3, deixar a descrição vazia e confirmar.
- Esperado: o sistema rejeita a operação.

[FA3] NOME DUPLICADO
- No passo 1 ou 3, informar o nome "Supervisor", já usado por outro cargo.
- Esperado: o sistema rejeita a operação e preserva os cadastros existentes.

[FA4] PESQUISA SEM CORRESPONDÊNCIA
- Pesquisar por um nome que não pertença a cargo cadastrado.
- Esperado: o sistema retorna uma consulta sem registros correspondentes.

[RN] REGRAS DE NEGÓCIO
RN1. Nome e descrição são obrigatórios.
RN2. O status inicial do cargo é ativo por padrão.
RN3. Não são permitidos cargos com nomes duplicados.
RN4. A consulta permite pesquisar cargos pelo nome.
RN5. Não há operação de exclusão de cargos neste requisito.

RESULTADOS ESPERADOS
- O cargo válido é cadastrado como ativo, localizado e atualizado.
- Campos obrigatórios vazios e nome duplicado são rejeitados.
"""
