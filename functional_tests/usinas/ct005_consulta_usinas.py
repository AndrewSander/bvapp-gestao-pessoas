"""
CT005 — Pesquisa e filtragem de usinas
Autor: Andrew Sander Felix de Aragão Pinheiro
Objetivo: Verificar a pesquisa e a filtragem de usinas cadastradas sem repetir
          as operações de manutenção.
Requisito relacionado: RF003 — Gestão de usinas.
Ator: Administrador do sistema, Gestor, Técnico, Financeiro ou Cooperado,
      conforme o perfil de consulta.
Pré-condições: Ator autenticado com acesso à consulta; usinas de teste
               cadastradas com nomes e status distintos.

DADOS DE TESTE
- Usina A: nome "Usina Solar Aurora", status ativo.
- Usina B: nome "Usina Solar Horizonte", status inativo.
- Termos de pesquisa: "Aurora" e "Usina inexistente".
- Filtros de status: ativo e inativo.

[FP] FLUXO PRINCIPAL
1. O ator acessa a consulta de usinas.
   Esperado: o sistema apresenta as usinas disponíveis para seu perfil.
2. O ator pesquisa pelo nome "Aurora".
   Esperado: o sistema apresenta a Usina A e não apresenta a Usina B entre os
   resultados correspondentes à pesquisa.
3. O ator limpa a pesquisa e aplica o filtro de status inativo.
   Esperado: o sistema apresenta a Usina B e não apresenta a Usina A.
4. O ator aplica a pesquisa "Solar Horizonte" com o filtro inativo.
   Esperado: o sistema apresenta a Usina B, que atende aos dois critérios.

[FA1] PESQUISA SEM CORRESPONDÊNCIA
- Pesquisar por "Usina inexistente".
- Esperado: o sistema retorna uma consulta sem registros correspondentes.

[FA2] FILTRO SEM CORRESPONDÊNCIA
- Aplicar um filtro para o qual não existam usinas disponíveis ao perfil.
- Esperado: o sistema retorna uma consulta sem registros correspondentes.

[RN] REGRAS DE NEGÓCIO
RN1. A consulta permite pesquisar usinas.
RN2. Os resultados devem respeitar os critérios de pesquisa e filtragem
     informados e o perfil de consulta do ator.

RESULTADOS ESPERADOS
- As pesquisas e os filtros apresentam somente as usinas correspondentes.
- Consultas sem correspondência não apresentam registros indevidos.
"""
