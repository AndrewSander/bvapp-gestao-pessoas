"""
CT004 — Manutenção de usinas: cadastrar, consultar e atualizar
Autor: Andrew Sander Felix de Aragão Pinheiro
Objetivo: Verificar o cadastro, a consulta e a atualização de usinas, incluindo
          as validações dos dados obrigatórios.
Requisito relacionado: RF003 — Gestão de usinas.
Ator: Administrador do sistema, Gestor ou Técnico.
Pré-condições: Ator autenticado; usina de teste ainda não cadastrada; dados
               válidos disponíveis para o cadastro.

DADOS DE TESTE
- Usina A: nome "Usina Solar Aurora", endereço completo "Rodovia PB-008,
  km 10, Zona Rural, Conde/PB, CEP 58322-000", potência instalada 500 kW e
  status ativo.
- Opcionais: descrição "Unidade de geração solar" e instalação em 20/06/2024.
- Atualização: potência instalada 550 kW e descrição "Unidade solar ampliada".

[FP] FLUXO PRINCIPAL
1. O ator acessa o cadastro, informa os dados da Usina A e confirma.
   Esperado: o sistema valida e cadastra a usina.
2. O ator pesquisa a Usina A e abre seu cadastro.
   Esperado: o sistema localiza e apresenta os dados informados.
3. O ator altera a potência e a descrição para os valores de atualização.
   Esperado: o sistema valida e mantém os novos dados.
4. O ator consulta novamente a Usina A.
   Esperado: potência de 550 kW e descrição atualizada são apresentadas.

[FA1] NOME DUPLICADO
- No passo 1 ou 3, informar nome já utilizado por outra usina, ainda que o
  endereço seja diferente.
- Esperado: o sistema rejeita a operação.

[FA2] ENDEREÇO DUPLICADO
- No passo 1 ou 3, informar endereço já cadastrado para outra usina, ainda que
  o nome seja diferente.
- Esperado: o sistema rejeita a operação.

[FA3] CEP INVÁLIDO
- No passo 1 ou 3, informar um CEP inválido.
- Esperado: o sistema rejeita a operação.

[FA4] CAMPO OBRIGATÓRIO AUSENTE
- No passo 1 ou 3, omitir nome, endereço completo, potência ou status.
- Esperado: o sistema rejeita a operação e não grava dados incompletos.

[FA5] POTÊNCIA NÃO POSITIVA
- No passo 1 ou 3, informar potência instalada igual ou menor que zero.
- Esperado: o sistema rejeita a operação.

[RN] REGRAS DE NEGÓCIO
RN1. Nome, endereço completo, potência instalada maior que zero e status são
     obrigatórios; descrição e data de instalação são opcionais.
RN2. O CEP deve ser válido.
RN3. Nome e endereço são únicos de forma independente.
RN4. Não há operação de exclusão de usinas neste requisito.

RESULTADOS ESPERADOS
- A usina válida é cadastrada, localizada e atualizada.
- Operações com duplicidade, CEP inválido, ausência de campo obrigatório ou
  potência não positiva são rejeitadas sem modificar os dados válidos.
"""
