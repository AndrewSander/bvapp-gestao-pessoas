"""
CT004 — Gestão de Cargos Corporativos
Autor: Andrew Sander Felix de Aragão Pinheiro
Objetivo: Verificar cadastro, consulta, pesquisa, atualização, associações,
          histórico e mudanças de status de cargos corporativos.
Requisito funcional relacionado: RF004 — Gestão de Cargos Corporativos.
Atores: Administrador do sistema e Gestor; Financeiro nas consultas permitidas
        por seu perfil.
Pré-condições: Ator autenticado e com acesso à operação; dados de teste e
               atribuições previamente registrados.

DADOS DE TESTE
- Cargo A: nome "Analista de Operações", descrição "Analisa as operações".
- Atualização do Cargo A: nome "Analista de Operações Sênior" e descrição
  "Analisa e acompanha as operações".
- Cargo B: nome "Supervisor", descrição "Supervisiona as operações", ativo e
  atualmente associado à cooperada Ana Martins pelo vínculo V1.
- Histórico do Cargo B: Bruno Lima desatribuído em 10/08/2025 e Ana Martins
  atribuída em 11/08/2025.
- Cargo C: nome "Assistente", sem cooperado atualmente associado e sem histórico.

[FP1] CADASTRO DE CARGO CORPORATIVO
1. O Administrador do sistema ou Gestor acessa o cadastro de cargos.
   Esperado: o sistema disponibiliza nome e descrição para preenchimento.
2. O ator informa os dados do Cargo A e confirma.
   Esperado: o sistema valida e cadastra o cargo com status inicial ativo.
3. O ator abre o cadastro recém-criado.
   Esperado: o sistema apresenta nome, descrição e status ativo.

[FP2] CONSULTA E PESQUISA DE CARGO
1. O ator com perfil de consulta acessa a relação de cargos corporativos.
   Esperado: o sistema apresenta os cargos disponíveis para seu perfil.
2. O ator pesquisa pelo nome "Analista de Operações".
   Esperado: o sistema localiza o Cargo A.
3. O ator abre o resultado.
   Esperado: o sistema apresenta os detalhes do Cargo A.

[FP3] ATUALIZAÇÃO DE CARGO CORPORATIVO
1. O Administrador do sistema ou Gestor abre o Cargo A para edição.
   Esperado: o sistema apresenta os dados atuais.
2. O ator altera nome e descrição para os valores de atualização e confirma.
   Esperado: o sistema valida e mantém os novos dados.
3. O ator pesquisa pelo nome atualizado.
   Esperado: o sistema localiza e apresenta o cargo com os novos dados.

[FP4] CONSULTA DO COOPERADO ASSOCIADO E DO HISTÓRICO
1. O ator com perfil de consulta abre os detalhes do Cargo B.
   Esperado: o sistema apresenta Ana Martins como cooperada atualmente
   associada ao cargo.
2. O ator acessa o histórico de atribuições e desatribuições do Cargo B.
   Esperado: o sistema apresenta a desatribuição de Bruno Lima em 10/08/2025 e
   a atribuição de Ana Martins em 11/08/2025.
3. O ator retorna aos detalhes do cargo.
   Esperado: a consulta não altera a associação atual nem o histórico.

[FP5] ATIVAÇÃO E INATIVAÇÃO DE CARGO CORPORATIVO
1. O Administrador do sistema ou Gestor inativa o Cargo B.
   Esperado: o sistema altera seu status para inativo.
2. O ator consulta o Cargo B e o vínculo V1.
   Esperado: o status inativo é apresentado e V1 permanece ativo.
3. O ator ativa novamente o Cargo B e repete a consulta.
   Esperado: o status volta a ativo e V1 permanece ativo.

[FA1] NOME AUSENTE — FP1 E FP3
- Deixar o nome vazio e confirmar o cadastro ou a atualização.
- Esperado: o sistema rejeita a operação.

[FA2] DESCRIÇÃO AUSENTE — FP1 E FP3
- Deixar a descrição vazia e confirmar o cadastro ou a atualização.
- Esperado: o sistema rejeita a operação.

[FA3] NOME DUPLICADO — FP1 E FP3
- Informar nome já utilizado por outro cargo.
- Esperado: o sistema rejeita a operação e preserva os cadastros existentes.

[FA4] PESQUISA SEM CORRESPONDÊNCIA — FP2
- Pesquisar por um nome que não pertença a cargo cadastrado.
- Esperado: o sistema retorna a consulta sem registros correspondentes.

[FA5] CARGO SEM COOPERADO ASSOCIADO — FP4
- Consultar os detalhes do Cargo C.
- Esperado: o sistema apresenta que não há cooperado atualmente associado.

[FA6] CARGO SEM HISTÓRICO — FP4
- Consultar o histórico do Cargo C.
- Esperado: o sistema apresenta a consulta sem atribuições ou desatribuições.

[RN] REGRAS DE NEGÓCIO
RN1. Nome e descrição são obrigatórios.
RN2. O status inicial do cargo é ativo por padrão.
RN3. Não são permitidos cargos com nomes duplicados.
RN4. A consulta permite pesquisar cargos pelo nome e visualizar o cooperado
     atualmente associado, quando houver.
RN5. O histórico apresenta atribuições e desatribuições, sem representar
     auditoria de alterações cadastrais.
RN6. A alteração de status não encerra automaticamente vínculos existentes.
RN7. Não há operação de exclusão de cargos neste requisito.

RESULTADOS ESPERADOS
- O cargo válido é cadastrado como ativo, pesquisado, consultado e atualizado.
- Campos obrigatórios vazios e nomes duplicados são rejeitados.
- A associação atual e o histórico são apresentados sem alteração dos dados.
- As mudanças de status preservam os vínculos existentes.
"""
