"""
CT001 — Gestão de Cooperados
Autor: Andrew Sander Felix de Aragão Pinheiro
Objetivo: Verificar cadastro, consulta, pesquisa, atualização, exclusão lógica
          e mudanças de status de cooperados.
Requisito funcional relacionado: RF001 — Gestão de Cooperados.
Atores: Administrador do sistema e Gestor; Técnico e Financeiro nas consultas
        permitidas por seus perfis.
Pré-condições: Ator autenticado e com acesso à operação; dados de teste
               disponíveis; vínculos V1 e V2 previamente existentes.

DADOS DE TESTE
- Cooperado A: nome "Ana Martins", nascimento em 15/04/1990, nacionalidade
  "brasileira", estado civil "solteira", CPF 529.982.247-25, profissão
  "engenheira", endereço completo "Rua das Flores, 100, Centro, João
  Pessoa/PB, CEP 58000-000", cota 10, telefone (83) 99999-0001, email
  ana.martins@example.com, ingresso em 10/03/2024 e status ativo.
- Opcionais do Cooperado A: RG 1234567 e órgão expedidor SSP/PB.
- Atualização: profissão "engenheira de operações", telefone (83) 99999-0002
  e email ana.atualizada@example.com.
- Cooperado B: cadastro ativo com CPF e email diferentes; vínculo V1 existente.
- Cooperado C: cadastro ativo destinado à exclusão lógica; vínculo V2 existente.

[FP1] CADASTRO DE COOPERADO
1. O Administrador do sistema ou Gestor acessa o cadastro de cooperados.
   Esperado: o sistema disponibiliza os campos obrigatórios e os opcionais.
2. O ator informa os dados do Cooperado A, incluindo os opcionais, e confirma.
   Esperado: o sistema valida e cadastra o cooperado com os dados informados.
3. O ator abre o cadastro recém-criado.
   Esperado: o sistema apresenta os dados obrigatórios e opcionais persistidos.

[FP2] CONSULTA E PESQUISA DE COOPERADO
1. O ator com perfil de consulta acessa a relação de cooperados.
   Esperado: o sistema apresenta os cooperados disponíveis para seu perfil.
2. O ator pesquisa o Cooperado A pelo nome e, depois, pelo CPF.
   Esperado: o sistema localiza o mesmo cadastro em ambas as pesquisas.
3. O ator abre o resultado.
   Esperado: o sistema apresenta os dados cadastrais do Cooperado A.

[FP3] ATUALIZAÇÃO DE COOPERADO
1. O Administrador do sistema ou Gestor abre o cadastro do Cooperado A.
   Esperado: o sistema apresenta os dados atuais para edição.
2. O ator altera profissão, telefone e email para os valores de atualização.
   Esperado: o sistema valida e mantém os novos dados.
3. O ator consulta novamente o Cooperado A.
   Esperado: o sistema apresenta os dados atualizados e preserva os demais.

[FP4] EXCLUSÃO LÓGICA DE COOPERADO
1. O Administrador do sistema ou Gestor solicita a exclusão do Cooperado C.
   Esperado: o sistema realiza a exclusão lógica sem apagar fisicamente o
   registro.
2. O ator pesquisa o Cooperado C em uma consulta usual.
   Esperado: o sistema não apresenta o registro logicamente excluído.

[FP5] ATIVAÇÃO E INATIVAÇÃO DE COOPERADO
1. O Administrador do sistema ou Gestor inativa o Cooperado B.
   Esperado: o sistema altera seu status para inativo.
2. O ator consulta o Cooperado B e o vínculo V1.
   Esperado: o status inativo é apresentado e V1 permanece existente.
3. O ator ativa novamente o Cooperado B e repete a consulta.
   Esperado: o status volta a ativo e V1 permanece existente.

[FA1] CAMPO OBRIGATÓRIO AUSENTE — FP1 E FP3
- Omitir um dado obrigatório no cadastro ou na atualização e confirmar.
- Esperado: o sistema rejeita a operação e não grava dados incompletos.

[FA2] CPF OU EMAIL DUPLICADO — FP1 E FP3
- Informar CPF ou email já utilizado por outro cooperado.
- Esperado: o sistema rejeita a operação e preserva os cadastros existentes.

[FA3] DATA DE NASCIMENTO FUTURA — FP1 E FP3
- Informar uma data de nascimento posterior à data atual.
- Esperado: o sistema rejeita a operação.

[FA4] CEP INVÁLIDO — FP1 E FP3
- Informar um CEP inválido no endereço.
- Esperado: o sistema rejeita a operação.

[FA5] PESQUISA SEM CORRESPONDÊNCIA — FP2
- Pesquisar por nome ou CPF inexistente.
- Esperado: o sistema retorna a consulta sem registros correspondentes.

[RN] REGRAS DE NEGÓCIO
RN1. Nome, data de nascimento, nacionalidade, estado civil, CPF, profissão,
     endereço completo, cota, telefone, email, data de ingresso e status são
     obrigatórios; RG e órgão expedidor são opcionais.
RN2. CPF e email não podem estar duplicados; a data de nascimento não pode ser
     futura e o CEP deve ser válido.
RN3. A exclusão é lógica: retira o registro das consultas usuais sem apagá-lo
     fisicamente.
RN4. A inativação não encerra automaticamente vínculos existentes.
RN5. Exclusão lógica e inativação são operações distintas.

RESULTADOS ESPERADOS
- O cadastro válido é persistido e pode ser pesquisado, consultado e atualizado.
- Dados inválidos são rejeitados sem modificar registros válidos.
- O registro excluído logicamente não aparece nas consultas usuais e não é
  apagado fisicamente.
- As mudanças de status são apresentadas e preservam os vínculos existentes.
"""
