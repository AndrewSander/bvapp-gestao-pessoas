"""
CT002 — Ativação e inativação de cooperados
Autor: Andrew Sander Felix de Aragão Pinheiro
Objetivo: Verificar as alterações de status de um cooperado e a preservação
          dos vínculos já existentes.
Requisito relacionado: RF001 — Gestão de cooperados.
Ator: Administrador do sistema ou Gestor.
Pré-condições: Ator autenticado; Cooperado A cadastrado e ativo; Cooperado A
               possui ao menos um vínculo existente identificável.

DADOS DE TESTE
- Cooperado A: status inicial ativo.
- Vínculo V1: vínculo existente do Cooperado A.
- Estados de destino: inativo e ativo.

[FP] FLUXO PRINCIPAL
1. O ator consulta o Cooperado A e solicita sua inativação.
   Esperado: o sistema altera o status do cooperado para inativo.
2. O ator consulta o Cooperado A e o vínculo V1.
   Esperado: o status inativo é apresentado e o vínculo V1 permanece existente.
3. O ator solicita a ativação do Cooperado A.
   Esperado: o sistema altera o status do cooperado para ativo.
4. O ator consulta novamente o Cooperado A e o vínculo V1.
   Esperado: o status ativo é apresentado e o vínculo V1 permanece existente.

[FA1] COOPERADO JÁ INATIVO
- Solicitar a inativação quando o Cooperado A já estiver inativo.
- Esperado: o sistema mantém o estado inativo sem alterar o vínculo V1.

[FA2] COOPERADO JÁ ATIVO
- Solicitar a ativação quando o Cooperado A já estiver ativo.
- Esperado: o sistema mantém o estado ativo sem alterar o vínculo V1.

[RN] REGRAS DE NEGÓCIO
RN1. O status do cooperado pode ser ativo ou inativo.
RN2. A inativação não encerra automaticamente vínculos existentes.

RESULTADOS ESPERADOS
- As mudanças entre ativo e inativo ficam refletidas na consulta do cooperado.
- O vínculo V1 é preservado durante a inativação e a posterior ativação.
"""
