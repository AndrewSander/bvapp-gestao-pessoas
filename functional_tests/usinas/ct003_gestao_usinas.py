"""
CT003 — Gestão de Usinas
Autor: Andrew Sander Felix de Aragão Pinheiro
Objetivo: Verificar cadastro, consulta, pesquisa, filtragem, atualização,
          visualização de rateios e mudanças de status de usinas.
Requisito funcional relacionado: RF003 — Gestão de Usinas.
Atores: Administrador do sistema, Gestor e Técnico; Financeiro e Cooperado nas
        consultas permitidas por seus perfis.
Pré-condições: Ator autenticado e com acesso à operação; dados de teste
               disponíveis; rateios R1 e R2 e associação A1 existentes.

DADOS DE TESTE
- Usina A: nome "Usina Solar Aurora", endereço completo "Rodovia PB-008,
  km 10, Zona Rural, Conde/PB, CEP 58322-000", potência instalada 500 kW,
  status ativo, descrição "Unidade de geração solar" e instalação em 20/06/2024.
- Atualização da Usina A: potência 550 kW e descrição "Unidade solar ampliada".
- Usina B: nome "Usina Solar Horizonte", endereço e CEP distintos, potência
  positiva e status inativo; rateios R1 e R2 e associação A1 existentes.
- Usina C: cadastro válido sem rateios associados.

[FP1] CADASTRO DE USINA
1. O Administrador do sistema, Gestor ou Técnico acessa o cadastro de usinas.
   Esperado: o sistema disponibiliza os campos obrigatórios e os opcionais
   descrição e data de instalação.
2. O ator informa os dados da Usina A e confirma.
   Esperado: o sistema valida o endereço, o CEP e a potência positiva e
   cadastra a usina.
3. O ator abre o cadastro recém-criado.
   Esperado: o sistema apresenta todos os dados persistidos.

[FP2] CONSULTA, PESQUISA E FILTRAGEM DE USINAS
1. O ator com perfil de consulta acessa a relação de usinas.
   Esperado: o sistema apresenta as usinas disponíveis para seu perfil.
2. O ator pesquisa pelo nome "Usina Solar Aurora".
   Esperado: o sistema apresenta a Usina A entre os resultados correspondentes.
3. O ator limpa a pesquisa e filtra pelo status inativo.
   Esperado: o sistema apresenta a Usina B e não apresenta a Usina A.
4. O ator combina o nome "Horizonte" com o status inativo.
   Esperado: o sistema apresenta a Usina B, que atende aos dois critérios.

[FP3] ATUALIZAÇÃO DE USINA
1. O Administrador do sistema, Gestor ou Técnico abre a Usina A para edição.
   Esperado: o sistema apresenta os dados atuais.
2. O ator altera potência e descrição para os valores de atualização.
   Esperado: o sistema valida e mantém os novos dados.
3. O ator consulta novamente a Usina A.
   Esperado: potência de 550 kW e descrição atualizada são apresentadas.

[FP4] CONSULTA DOS RATEIOS ASSOCIADOS
1. O ator com perfil de consulta abre os detalhes da Usina B.
   Esperado: o sistema apresenta a usina selecionada.
2. O ator acessa a visualização de rateios associados.
   Esperado: o sistema apresenta R1 e R2 vinculados à Usina B.
3. O ator retorna aos detalhes da usina.
   Esperado: a consulta não altera os rateios nem o cadastro.

[FP5] ATIVAÇÃO E INATIVAÇÃO DE USINA
1. O Administrador do sistema, Gestor ou Técnico ativa a Usina B.
   Esperado: o sistema altera seu status para ativo.
2. O ator consulta a Usina B, os rateios R1 e R2 e a associação A1.
   Esperado: o novo status é apresentado; R1, R2 e A1 permanecem existentes.
3. O ator inativa novamente a Usina B e repete a consulta.
   Esperado: o status volta a inativo; R1, R2 e A1 permanecem existentes.

[FA1] CAMPO OBRIGATÓRIO AUSENTE — FP1 E FP3
- Omitir nome, endereço completo, potência instalada ou status.
- Esperado: o sistema rejeita a operação e não grava dados incompletos.

[FA2] POTÊNCIA NÃO POSITIVA — FP1 E FP3
- Informar potência instalada igual ou menor que zero.
- Esperado: o sistema rejeita a operação.

[FA3] ENDEREÇO OU CEP INVÁLIDO — FP1 E FP3
- Informar endereço incompleto ou CEP inválido.
- Esperado: o sistema rejeita a operação.

[FA4] NOME DUPLICADO — FP1 E FP3
- Informar nome já utilizado por outra usina, mesmo com endereço diferente.
- Esperado: o sistema rejeita a operação.

[FA5] ENDEREÇO DUPLICADO — FP1 E FP3
- Informar endereço já cadastrado, mesmo com nome diferente.
- Esperado: o sistema rejeita a operação.

[FA6] PESQUISA OU FILTRO SEM CORRESPONDÊNCIA — FP2
- Informar critérios que não correspondam a nenhuma usina disponível.
- Esperado: o sistema retorna a consulta sem registros correspondentes.

[FA7] USINA SEM RATEIOS — FP4
- Consultar os rateios associados à Usina C.
- Esperado: o sistema apresenta a consulta sem rateios associados.

[RN] REGRAS DE NEGÓCIO
RN1. Nome, endereço completo, potência instalada maior que zero e status são
     obrigatórios; descrição e data de instalação são opcionais.
RN2. O endereço deve ser completo e o CEP deve ser válido.
RN3. Nome e endereço são únicos de forma independente.
RN4. A consulta de rateios não calcula, distribui, cria ou altera rateios.
RN5. Mudanças de status não alteram automaticamente rateios ou associações
     existentes.
RN6. Não há operação de exclusão de usinas neste requisito.

RESULTADOS ESPERADOS
- A usina válida é cadastrada, pesquisada, filtrada, consultada e atualizada.
- Dados inválidos ou duplicados são rejeitados sem modificar registros válidos.
- Os rateios associados são apresentados sem alteração.
- As mudanças de status preservam os rateios e as associações existentes.
"""
