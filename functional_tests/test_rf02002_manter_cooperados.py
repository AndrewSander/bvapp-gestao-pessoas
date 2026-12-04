'''
UC001 - Manter cooperados

Objetivo: Permitir a manutenção dos dados cadastrais e do status de cooperados.

Requisitos:
- RF02002

Atores:
- Administrador do sistema
- Financeiro (consulta)
- Técnico (consulta)

Responsável pela elaboração: Andrew Sander Felix de Aragão Pinheiro
'''

# 🟢 [FP] - FLUXO PRINCIPAL
# ---------------------------------------------------------------

# O Administrador do sistema acessa a página "Cooperados".

# O sistema exibe a listagem de cooperados, o campo de pesquisa e as opções:
# - Botão "Pesquisar"
# - Botão "Cadastrar cooperado"

# O ator seleciona "Cadastrar cooperado".

# O sistema exibe a página "Cadastrar cooperado" contendo os campos:
# - Nome
# - Data de nascimento
# - Nacionalidade
# - Estado civil
# - CPF
# - RG (opcional)
# - Órgão expedidor (opcional)
# - Profissão
# - Logradouro
# - Número
# - Complemento (opcional)
# - Bairro
# - Município
# - Estado
# - CEP
# - Cota
# - Telefone
# - Email
# - Data de ingresso
# - Status, com as opções "Ativo" e "Inativo"
# - Opções
# -- Botão "Salvar"
# -- Botão "Cancelar"

# O ator informa:
# - Nome: "Ana Martins"
# - Data de nascimento: "15/04/1990"
# - Nacionalidade: "brasileira"
# - Estado civil: "solteira"
# - CPF: "529.982.247-25"
# - RG: "1234567"
# - Órgão expedidor: "SSP/PB"
# - Profissão: "engenheira"
# - Logradouro: "Rua das Flores"
# - Número: "100"
# - Complemento: "Apartamento 201"
# - Bairro: "Centro"
# - Município: "João Pessoa"
# - Estado: "PB"
# - CEP: "58000-000"
# - Cota: "10"
# - Telefone: "(83) 99999-0001"
# - Email: "ana.martins@example.com"
# - Data de ingresso: "10/03/2024"
# - Status: "Ativo"

# O ator seleciona "Salvar". [A6][E1][E2][E3][E4][E5]

# O sistema valida os dados informados. [RN1][RN2][RN3][RN5]

# O sistema cadastra o cooperado e exibe a mensagem
# "Cooperado cadastrado com sucesso".

# O sistema retorna à página "Cooperados".

# O ator verifica "Ana Martins", o CPF "529.982.247-25" e o status "Ativo"
# na listagem. [A1][A2][A3][A4][A5][A7][A8]


# 🟠 [A1] - BUSCAR COOPERADO
# ---------------------------------------------------------------

# Como pré-condição, "Ana Martins" está cadastrada.

# O Administrador do sistema, o Financeiro ou o Técnico acessa a página
# "Cooperados", conforme as permissões de consulta de seu perfil.

# O ator informa "Ana Martins" no campo de pesquisa e seleciona "Pesquisar".

# O sistema apresenta o cadastro de "Ana Martins" entre os resultados.

# O ator substitui o termo pelo CPF "529.982.247-25" e seleciona "Pesquisar".

# O sistema apresenta o mesmo cadastro entre os resultados.


# 🟠 [A2] - CONSULTAR DETALHES DO COOPERADO
# ---------------------------------------------------------------

# Como pré-condição, "Ana Martins" está cadastrada.

# O ator executa [A1].

# O ator seleciona "Detalhes" no resultado de "Ana Martins".

# O sistema exibe a página "Detalhes do cooperado" com todos os dados
# cadastrados, inclusive RG, órgão expedidor e status "Ativo".


# 🟠 [A3] - EDITAR COOPERADO
# ---------------------------------------------------------------

# Como pré-condição, "Ana Martins" está cadastrada com os dados do fluxo
# principal.

# O Administrador do sistema executa [A1].

# O ator seleciona "Editar" no resultado de "Ana Martins".

# O sistema exibe a página "Editar cooperado" com os dados atuais e os botões
# "Salvar" e "Cancelar".

# O ator altera a profissão para "engenheira de operações", o telefone para
# "(83) 99999-0002" e o email para "ana.atualizada@example.com".

# O ator mantém o CPF "529.982.247-25" do próprio cadastro.

# O ator seleciona "Salvar". [A6][E1][E2][E3][E4][E5]

# O sistema valida e atualiza os dados. [RN1][RN2][RN3]

# O sistema exibe a mensagem "Cooperado atualizado com sucesso".

# O ator executa [A2] e verifica os valores atualizados e a preservação dos
# demais dados.


# 🟠 [A4] - EXCLUIR LOGICAMENTE O COOPERADO
# ---------------------------------------------------------------

# Como pré-condição, o cooperado "Carlos Souza", CPF "111.444.777-35", está
# cadastrado e aparece nas consultas usuais.

# O Administrador do sistema pesquisa "Carlos Souza" e seleciona "Excluir".

# O sistema solicita a confirmação da exclusão.

# O ator seleciona "Confirmar exclusão".

# O sistema realiza a exclusão lógica e exibe a mensagem
# "Cooperado excluído com sucesso". [RN4]

# O ator pesquisa novamente por "Carlos Souza".

# O sistema informa "Nenhum cooperado encontrado", e o ator verifica que o
# registro não aparece na listagem usual. A preservação física do registro será
# verificada pelos testes unitários do armazenamento ou serviço. [RN4]


# 🟠 [A5] - INATIVAR E REATIVAR O COOPERADO
# ---------------------------------------------------------------

# Como pré-condição, "Ana Martins" está cadastrada com status "Ativo".

# O Administrador do sistema executa [A1] e seleciona "Inativar".

# O sistema solicita confirmação, e o ator seleciona "Confirmar".

# O sistema altera o status para "Inativo" e exibe a mensagem
# "Status do cooperado atualizado com sucesso". [RN5]

# O ator consulta os detalhes e verifica o status "Inativo".

# O ator retorna à listagem, pesquisa "Ana Martins" e seleciona "Ativar".

# O sistema solicita confirmação, e o ator seleciona "Confirmar".

# O sistema altera o status para "Ativo". [RN5]

# O ator consulta os detalhes e verifica o status "Ativo".


# 🟠 [A6] - CANCELAR UMA OPERAÇÃO
# ---------------------------------------------------------------

# O Administrador do sistema abre a página de cadastro ou edição de cooperado.

# O ator altera um ou mais campos e seleciona "Cancelar" antes de salvar.

# O sistema retorna à página "Cooperados" sem cadastrar um novo registro nem
# persistir as alterações feitas no formulário.


# 🟠 [A7] - CADASTRAR SEM OS CAMPOS OPCIONAIS
# ---------------------------------------------------------------

# O Administrador do sistema abre a página "Cadastrar cooperado".

# O ator preenche todos os campos obrigatórios com dados válidos e distintos
# dos cadastros existentes, deixa complemento, RG e órgão expedidor vazios e
# seleciona "Salvar".

# O sistema valida os dados e cadastra o cooperado. [RN1][RN2][RN3]

# O ator consulta os detalhes e verifica que complemento, RG e órgão expedidor
# não foram informados.


# 🟠 [A8] - PESQUISAR SEM CORRESPONDÊNCIA
# ---------------------------------------------------------------

# O ator acessa a página "Cooperados", informa "Pessoa Inexistente" no campo
# de pesquisa e seleciona "Pesquisar".

# O sistema apresenta a mensagem "Nenhum cooperado encontrado" e não exibe
# registros na lista de resultados.


# 🔴 [E1] - CAMPO OBRIGATÓRIO NÃO PREENCHIDO
# ---------------------------------------------------------------

# Em tentativas independentes de cadastro e, quando o campo for editável, de
# edição, o Administrador do sistema omite individualmente cada um dos campos:
# - Nome
# - Data de nascimento
# - Nacionalidade
# - Estado civil
# - CPF
# - Profissão
# - Logradouro
# - Número
# - Bairro
# - Município
# - Estado
# - CEP
# - Cota
# - Telefone
# - Email
# - Data de ingresso
# - Status

# Em cada tentativa, o ator seleciona "Salvar".

# O sistema identifica o campo omitido, informa que ele é obrigatório, não
# conclui a operação e preserva os dados existentes. [RN1]


# 🔴 [E2] - CPF DUPLICADO
# ---------------------------------------------------------------

# Como pré-condição, "Bruno Lima" está cadastrado com o CPF
# "987.654.321-00".

# No cadastro ou na edição de outro cooperado, o Administrador do sistema
# informa o CPF "987.654.321-00" e seleciona "Salvar".

# O sistema informa "CPF já cadastrado", não conclui a operação e preserva os
# cadastros existentes. [RN2]

# Ao editar "Bruno Lima" mantendo o próprio CPF "987.654.321-00", o sistema
# não considera o registro como duplicado e permite salvar os demais dados
# válidos. [RN2]


# 🔴 [E3] - EMAIL DUPLICADO
# ---------------------------------------------------------------

# Como pré-condição, "Bruno Lima" está cadastrado com o email
# "bruno.lima@example.com".

# No cadastro ou na edição de outro cooperado, o Administrador do sistema
# informa "bruno.lima@example.com" e seleciona "Salvar".

# O sistema informa "Email já cadastrado", não conclui a operação e preserva
# os cadastros existentes. [RN2]

# Ao editar "Bruno Lima" mantendo o próprio email
# "bruno.lima@example.com", o sistema não considera o registro como duplicado
# e permite salvar os demais dados válidos. [RN2]


# 🔴 [E4] - DATA DE NASCIMENTO FUTURA
# ---------------------------------------------------------------

# No cadastro ou na edição, o Administrador do sistema informa "15/04/2090"
# no campo "Data de nascimento" e seleciona "Salvar".

# O sistema informa "Data de nascimento não pode ser futura", não conclui a
# operação e preserva os dados existentes. [RN3]


# 🔴 [E5] - CEP INVÁLIDO
# ---------------------------------------------------------------

# Em tentativas independentes de cadastro e edição, o Administrador do sistema
# informa "5800-00", que não possui o formato esperado, e "99999-999", que não
# pertence ao catálogo local de CEPs de referência.

# Em cada tentativa, o ator seleciona "Salvar".

# O sistema informa "CEP inválido", não conclui a operação e preserva os dados
# existentes. [RN3]


# 🟣 [RN1] - CAMPOS OBRIGATÓRIOS E OPCIONAIS
# ---------------------------------------------------------------

# Nome, data de nascimento, nacionalidade, estado civil, CPF, profissão,
# logradouro, número, bairro, município, estado, CEP, cota, telefone, email,
# data de ingresso e status são obrigatórios. Complemento, RG e órgão expedidor
# são opcionais.


# 🟣 [RN2] - UNICIDADE DE CPF E EMAIL
# ---------------------------------------------------------------

# CPF e email não podem estar associados a mais de um cooperado. Na edição, o
# próprio registro é desconsiderado na verificação de duplicidade.


# 🟣 [RN3] - VALIDAÇÃO DE DATA E CEP
# ---------------------------------------------------------------

# A data de nascimento não pode ser futura. O CEP deve seguir o formato
# "NNNNN-NNN" e pertencer ao catálogo local de CEPs de referência da aplicação
# didática; "58000-000" é um CEP válido desse catálogo.


# 🟣 [RN4] - EXCLUSÃO LÓGICA
# ---------------------------------------------------------------

# A exclusão retira o cooperado das consultas usuais sem apagar fisicamente o
# registro.


# 🟣 [RN5] - STATUS DO COOPERADO
# ---------------------------------------------------------------

# O status do cooperado pode ser "Ativo" ou "Inativo" e pode ser alterado pelo
# Administrador do sistema.


# 🔵 [DR] - DADOS E RESULTADOS ESPERADOS
# ---------------------------------------------------------------

# Entrada principal: dados válidos de "Ana Martins", CPF "529.982.247-25" e
# email "ana.martins@example.com".
# Saída principal: cooperado persistido, disponível para consulta e com status
# "Ativo".
# Saídas de validação: operações inválidas são rejeitadas sem modificar os
# registros existentes.
