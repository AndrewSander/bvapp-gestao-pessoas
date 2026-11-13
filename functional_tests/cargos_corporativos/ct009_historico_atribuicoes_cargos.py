"""
CT009 — Consulta do cargo associado e histórico de atribuições
Autor: Andrew Sander Felix de Aragão Pinheiro
Objetivo: Verificar a consulta detalhada do cooperado atualmente associado a
          um cargo e do histórico de atribuições e desatribuições.
Requisito relacionado: RF004 — Gestão de cargos corporativos.
Ator: Administrador do sistema, Gestor ou Financeiro, conforme o perfil de
      consulta.
Pré-condições: Ator autenticado com acesso à consulta; cargos Analista e
               Supervisor cadastrados; atribuições de teste já registradas.

DADOS DE TESTE
- Cargo Analista: atualmente associado à cooperada Ana Martins.
- Histórico do cargo Analista: cooperado Bruno Lima desatribuído em 10/08/2025
  e Ana Martins atribuída em 11/08/2025.
- Cargo Supervisor: sem cooperado atualmente associado.

[FP] FLUXO PRINCIPAL
1. O ator pesquisa o cargo Analista e abre seus detalhes.
   Esperado: o sistema apresenta Ana Martins como cooperada atualmente
   associada ao cargo.
2. O ator acessa o histórico de atribuições do cargo Analista.
   Esperado: o sistema apresenta a desatribuição de Bruno Lima em 10/08/2025 e
   a atribuição de Ana Martins em 11/08/2025.
3. O ator retorna aos detalhes do cargo.
   Esperado: a consulta não altera a associação atual nem o histórico.

[FA1] CARGO SEM COOPERADO ATUALMENTE ASSOCIADO
- Consultar os detalhes do cargo Supervisor.
- Esperado: o sistema apresenta que não há cooperado atualmente associado.

[FA2] CARGO SEM HISTÓRICO
- Consultar o histórico de um cargo sem atribuições ou desatribuições.
- Esperado: o sistema apresenta a consulta sem registros históricos.

[RN] REGRAS DE NEGÓCIO
RN1. O detalhe do cargo apresenta o cooperado atualmente associado, quando
     houver.
RN2. O histórico apresenta as atribuições e desatribuições registradas.
RN3. A consulta não altera o vínculo atual nem os registros históricos.

RESULTADOS ESPERADOS
- O cooperado atualmente associado ao cargo é identificado corretamente.
- As atribuições e desatribuições são apresentadas no histórico.
- A ausência de associação atual ou de histórico é representada sem criar
  dados inexistentes.
"""
