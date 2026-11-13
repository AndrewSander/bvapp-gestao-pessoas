"""
CT002 — Atribuição de Cargos a Cooperados
Autor: Andrew Sander Felix de Aragão Pinheiro
Objetivo: Verificar atribuição, consulta e substituição do cargo ativo de um
          cooperado, incluindo o histórico dos vínculos.
Requisito funcional relacionado: RF002 — Atribuição de Cargos a Cooperados.
Atores: Administrador do sistema e Gestor.
Pré-condições: Ator autenticado; Cooperado A cadastrado; cargos Analista e
               Supervisor previamente cadastrados.

DADOS DE TESTE
- Cooperado A: Ana Martins.
- Cargo inicial: Analista.
- Cargo substituto: Supervisor.
- Data de desatribuição: data em que a substituição for confirmada.

[FP1] ATRIBUIÇÃO E CONSULTA DO CARGO
1. O ator seleciona o Cooperado A e o cargo existente Analista.
   Esperado: o sistema identifica o cooperado e o cargo selecionados.
2. O ator confirma a atribuição.
   Esperado: o sistema cria o vínculo ativo entre o Cooperado A e Analista.
3. O ator consulta os cargos atribuídos ao Cooperado A.
   Esperado: Analista é apresentado como cargo ativo.

[FP2] SUBSTITUIÇÃO DO CARGO ATIVO
1. O ator seleciona o vínculo ativo com Analista e solicita sua substituição
   pelo cargo Supervisor.
   Esperado: o sistema permite selecionar o outro cargo existente.
2. O ator confirma a substituição.
   Esperado: o sistema desativa o vínculo com Analista, registra a data de
   desatribuição e cria o vínculo ativo com Supervisor.
3. O ator consulta novamente o cargo atual do Cooperado A.
   Esperado: Supervisor é apresentado como cargo ativo.

[FP3] CONSULTA DO HISTÓRICO DE ATRIBUIÇÕES
1. O ator acessa o histórico de cargos após a substituição.
   Esperado: o sistema apresenta Analista como desativado, com a data de
   desatribuição, e Supervisor como vínculo ativo.

[FA1] ATRIBUIÇÃO REPETIDA — FP1 E FP2
- Enquanto Supervisor estiver ativo, tentar atribuí-lo novamente ao Cooperado A.
- Esperado: o sistema rejeita a nova atribuição e mantém um único vínculo ativo
  desse cargo para o cooperado.

[FA2] CARGO INEXISTENTE — FP1 E FP2
- Tentar atribuir ao Cooperado A um cargo que não esteja cadastrado.
- Esperado: o sistema não realiza a atribuição.

[RN] REGRAS DE NEGÓCIO
RN1. Somente um cargo corporativo existente pode ser atribuído.
RN2. A substituição desativa o vínculo anterior e registra sua data de
     desatribuição.
RN3. O mesmo cargo já ativo não pode ser novamente atribuído ao cooperado.
RN4. A consulta apresenta o cargo ativo e o histórico de atribuições.

RESULTADOS ESPERADOS
- O cargo existente é atribuído e apresentado como ativo.
- A substituição mantém Supervisor ativo e registra Analista como desativado,
  com sua data de desatribuição.
- O histórico representa os vínculos e a tentativa de repetição é rejeitada.
"""
