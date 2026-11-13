"""
CT010 — Ativação e inativação de cargos corporativos
Autor: Andrew Sander Felix de Aragão Pinheiro
Objetivo: Verificar as alterações de status de um cargo corporativo e a
          preservação dos vínculos existentes.
Requisito relacionado: RF004 — Gestão de cargos corporativos.
Ator: Administrador do sistema ou Gestor.
Pré-condições: Ator autenticado; cargo Analista cadastrado e ativo; cargo
               associado à cooperada Ana Martins por vínculo V1.

DADOS DE TESTE
- Cargo: Analista.
- Status inicial: ativo.
- Vínculo existente: V1 com Ana Martins.
- Estados de destino: inativo e ativo.

[FP] FLUXO PRINCIPAL
1. O ator consulta o cargo Analista e solicita sua inativação.
   Esperado: o sistema altera o status do cargo para inativo.
2. O ator consulta o cargo e o vínculo V1.
   Esperado: o status inativo é apresentado e V1 permanece ativo.
3. O ator solicita a ativação do cargo Analista.
   Esperado: o sistema altera o status do cargo para ativo.
4. O ator consulta novamente o cargo e o vínculo V1.
   Esperado: o status ativo é apresentado e V1 permanece ativo.

[FA1] CARGO JÁ INATIVO
- Solicitar a inativação quando o cargo já estiver inativo.
- Esperado: o sistema mantém o estado inativo sem encerrar V1.

[FA2] CARGO JÁ ATIVO
- Solicitar a ativação quando o cargo já estiver ativo.
- Esperado: o sistema mantém o estado ativo sem alterar V1.

[RN] REGRAS DE NEGÓCIO
RN1. O status do cargo pode ser ativo ou inativo.
RN2. A alteração de status não encerra automaticamente vínculos existentes.

RESULTADOS ESPERADOS
- As mudanças entre ativo e inativo ficam refletidas na consulta do cargo.
- V1 permanece ativo durante a inativação e a posterior ativação do cargo.
"""
