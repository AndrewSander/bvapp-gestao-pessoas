"""
CT006 — Consulta de rateios associados a uma usina
Autor: Andrew Sander Felix de Aragão Pinheiro
Objetivo: Verificar a visualização dos rateios associados a uma usina, sem
          alterar ou calcular rateios.
Requisito relacionado: RF003 — Gestão de usinas.
Ator: Administrador do sistema, Gestor, Técnico, Financeiro ou Cooperado,
      conforme o perfil de consulta.
Pré-condições: Ator autenticado com acesso à consulta; Usina A cadastrada;
               rateios R1 e R2 previamente associados à Usina A.

DADOS DE TESTE
- Usina A: "Usina Solar Aurora".
- Rateios associados: R1 e R2.
- Usina B: "Usina Solar Horizonte", sem rateios associados.

[FP] FLUXO PRINCIPAL
1. O ator pesquisa e seleciona a Usina A.
   Esperado: o sistema apresenta os detalhes da usina selecionada.
2. O ator acessa a visualização de rateios associados.
   Esperado: o sistema apresenta R1 e R2 vinculados à Usina A.
3. O ator retorna aos detalhes da Usina A.
   Esperado: a consulta não altera os rateios nem o cadastro da usina.

[FA1] USINA SEM RATEIOS ASSOCIADOS
- Selecionar a Usina B e acessar a visualização de rateios.
- Esperado: o sistema apresenta a consulta sem rateios associados à Usina B.

[FA2] USINA NÃO LOCALIZADA
- Pesquisar uma usina inexistente.
- Esperado: o sistema não apresenta rateios de outra usina.

[RN] REGRAS DE NEGÓCIO
RN1. A consulta apresenta os rateios associados à usina selecionada.
RN2. Este cenário não calcula, distribui, cria ou altera rateios.

RESULTADOS ESPERADOS
- R1 e R2 são exibidos como associados à Usina A.
- Uma usina sem rateios resulta em visualização sem associações.
- A consulta não modifica usinas nem rateios.
"""
