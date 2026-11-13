"""
CT003 — Atribuição, substituição e consulta de cargos de cooperados
Autor: Andrew Sander Felix de Aragão Pinheiro
Objetivo: Verificar a atribuição de cargo a um cooperado, sua substituição,
          a consulta do vínculo ativo e o histórico de atribuições.
Requisito relacionado: RF002 — Atribuição de cargos a cooperados.
Ator: Administrador do sistema ou Gestor.
Pré-condições: Ator autenticado; Cooperado A cadastrado; cargos Analista e
               Supervisor previamente cadastrados.

DADOS DE TESTE
- Cooperado A: Ana Martins.
- Cargo inicial: Analista.
- Cargo substituto: Supervisor.
- Data de desatribuição: data em que a substituição for confirmada.

[FP] FLUXO PRINCIPAL
1. O ator seleciona o Cooperado A, escolhe o cargo Analista e confirma.
   Esperado: o sistema cria o vínculo ativo entre o cooperado e o cargo.
2. O ator consulta os cargos atribuídos ao Cooperado A.
   Esperado: o cargo Analista é apresentado como ativo.
3. O ator substitui o cargo Analista pelo cargo Supervisor.
   Esperado: o sistema desativa o vínculo com Analista, registra sua data de
   desatribuição e cria o vínculo ativo com Supervisor.
4. O ator consulta o cargo atual e o histórico do Cooperado A.
   Esperado: Supervisor aparece como cargo ativo; Analista aparece no histórico
   como desativado, com a respectiva data de desatribuição.

[FA1] REPETIÇÃO DO CARGO ATIVO
- Enquanto Supervisor estiver ativo, tentar atribuir Supervisor novamente ao
  Cooperado A.
- Esperado: o sistema rejeita a nova atribuição e mantém um único vínculo ativo
  desse cargo para o cooperado.

[FA2] CARGO INEXISTENTE
- Tentar atribuir um cargo que não esteja cadastrado.
- Esperado: a atribuição não é realizada, pois somente cargo existente pode
  ser atribuído.

[RN] REGRAS DE NEGÓCIO
RN1. Somente um cargo corporativo existente pode ser atribuído.
RN2. A substituição desativa o vínculo anterior e registra sua data de
     desatribuição.
RN3. O mesmo cargo já ativo não pode ser novamente atribuído ao cooperado.
RN4. A consulta deve apresentar o cargo ativo e o histórico de atribuições.

RESULTADOS ESPERADOS
- O primeiro cargo é atribuído e consultável.
- A substituição mantém Supervisor ativo e registra Analista no histórico com
  sua data de desatribuição.
- A tentativa de repetir um cargo já ativo é rejeitada.
"""
