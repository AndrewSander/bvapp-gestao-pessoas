"""
CT007 — Ativação e inativação de usinas
Autor: Andrew Sander Felix de Aragão Pinheiro
Objetivo: Verificar as alterações de status de uma usina e a preservação de
          seus rateios e associações existentes.
Requisito relacionado: RF003 — Gestão de usinas.
Ator: Administrador do sistema, Gestor ou Técnico.
Pré-condições: Ator autenticado; Usina A cadastrada e ativa; Usina A possui o
               rateio R1 e a associação A1, ambos identificáveis.

DADOS DE TESTE
- Usina A: status inicial ativo.
- Rateio existente: R1.
- Associação existente: A1.
- Estados de destino: inativo e ativo.

[FP] FLUXO PRINCIPAL
1. O ator consulta a Usina A e solicita sua inativação.
   Esperado: o sistema altera o status da usina para inativo.
2. O ator consulta a Usina A, o rateio R1 e a associação A1.
   Esperado: o status inativo é apresentado; R1 e A1 permanecem existentes.
3. O ator solicita a ativação da Usina A.
   Esperado: o sistema altera o status da usina para ativo.
4. O ator consulta novamente a Usina A, R1 e A1.
   Esperado: o status ativo é apresentado; R1 e A1 permanecem existentes.

[FA1] USINA JÁ INATIVA
- Solicitar a inativação quando a Usina A já estiver inativa.
- Esperado: o sistema mantém o estado inativo sem alterar R1 ou A1.

[FA2] USINA JÁ ATIVA
- Solicitar a ativação quando a Usina A já estiver ativa.
- Esperado: o sistema mantém o estado ativo sem alterar R1 ou A1.

[RN] REGRAS DE NEGÓCIO
RN1. O status da usina pode ser ativo ou inativo.
RN2. Mudanças de status não alteram automaticamente rateios ou associações
     existentes.

RESULTADOS ESPERADOS
- As mudanças entre ativo e inativo ficam refletidas na consulta da usina.
- R1 e A1 são preservados durante a inativação e a posterior ativação.
"""
