"""
CT001 — Manutenção de cooperados: criar, consultar, atualizar e excluir logicamente
Autor: Andrew Sander Felix de Aragão Pinheiro
Objetivo: Verificar o cadastro, a consulta, a atualização e a exclusão lógica
          de cooperados.
Requisito relacionado: RF001 — Gestão de cooperados.
Ator: Administrador do sistema ou Gestor.
Pré-condições: Ator autenticado; cooperado de teste ainda não cadastrado;
               dados válidos disponíveis para o cadastro.

DADOS DE TESTE
- Cooperado A: nome "Ana Martins", data de nascimento 15/04/1990,
  nacionalidade "brasileira", estado civil "solteira", CPF 529.982.247-25,
  profissão "engenheira", endereço completo "Rua das Flores, 100, Centro,
  João Pessoa/PB, CEP 58000-000", cota 10, telefone (83) 99999-0001,
  email ana.martins@example.com, data de ingresso 10/03/2024 e status ativo.
- RG 1234567 e órgão expedidor SSP/PB são informados, embora opcionais.
- Atualização: telefone (83) 99999-0002 e email ana.atualizada@example.com.

[FP] FLUXO PRINCIPAL
1. O ator acessa o cadastro, informa os dados do Cooperado A e confirma.
   Esperado: o sistema cadastra o cooperado com todos os dados informados.
2. O ator pesquisa o Cooperado A pelo nome ou CPF e abre seu cadastro.
   Esperado: o sistema localiza e apresenta os dados do cooperado.
3. O ator altera o telefone e o email para os valores de atualização e salva.
   Esperado: o sistema valida e mantém os novos dados no cadastro consultado.
4. O ator solicita a exclusão do Cooperado A.
   Esperado: o sistema realiza a exclusão lógica; o registro deixa de aparecer
   nas consultas usuais, mas permanece armazenado.

[FA1] CAMPO OBRIGATÓRIO AUSENTE
- No passo 1 ou 3, omitir um dos dados obrigatórios e confirmar.
- Esperado: o sistema rejeita a operação e não grava dados incompletos.

[FA2] CPF OU EMAIL DUPLICADO
- No passo 1 ou 3, informar CPF ou email já usado por outro cooperado.
- Esperado: o sistema rejeita a operação e preserva os cadastros existentes.

[FA3] DATA DE NASCIMENTO FUTURA
- No passo 1 ou 3, informar uma data de nascimento posterior à data atual.
- Esperado: o sistema rejeita a operação.

[FA4] CEP INVÁLIDO
- No passo 1 ou 3, informar um CEP inválido no endereço.
- Esperado: o sistema rejeita a operação.

[RN] REGRAS DE NEGÓCIO
RN1. Nome, data de nascimento, nacionalidade, estado civil, CPF, profissão,
     endereço completo, cota, telefone, email, data de ingresso e status são
     obrigatórios; RG e órgão expedidor são opcionais.
RN2. CPF e email não podem estar duplicados; a data de nascimento não pode
     ser futura e o CEP deve ser válido.
RN3. A exclusão é lógica e não apaga fisicamente o registro.

RESULTADOS ESPERADOS
- O cooperado válido é cadastrado, localizado e atualizado com os dados novos.
- Entradas inválidas não são persistidas.
- Após a exclusão lógica, o cooperado não aparece nas consultas usuais e seu
  registro permanece armazenado.
"""
