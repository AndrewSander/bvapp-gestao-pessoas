'''
UC004 - Manter cargos corporativos

Objetivo: Permitir a manutenção dos dados cadastrais e do status de cargos corporativos.

Requisitos:
- RF02018

Atores:
- Administrador do sistema
- Gestor
- Financeiro (consulta)

Responsável pela elaboração: Andrew Sander Felix de Aragão Pinheiro
'''

# 🟢 [FP] - FLUXO PRINCIPAL
# ---------------------------------------------------------------

# O Administrador do sistema ou o Gestor acessa a página
# "Cargos corporativos".

# O sistema exibe a listagem de cargos, o campo de pesquisa e as opções:
# - Botão "Pesquisar"
# - Botão "Cadastrar cargo"

# O ator seleciona "Cadastrar cargo".

# O sistema exibe a página "Cadastrar cargo corporativo" contendo os campos:
# - Nome
# - Descrição
# - Opções
# -- Botão "Salvar"
# -- Botão "Cancelar"

# O ator informa o nome "Analista de Operações" e a descrição
# "Analisa as operações".

# O ator seleciona "Salvar". [A8][E1][E2][E3]

# O sistema valida os dados informados. [RN1][RN3]

# O sistema cadastra o cargo com status inicial "Ativo" e exibe a mensagem
# "Cargo cadastrado com sucesso". [RN2]

# O sistema retorna à página "Cargos corporativos".

# O ator verifica "Analista de Operações" com o status "Ativo" na listagem.
# [A1][A2][A3][A4][A5][A6][A7][A9]


# 🟠 [A1] - BUSCAR CARGO PELO NOME
# ---------------------------------------------------------------

# Como pré-condição, "Analista de Operações" está cadastrado.

# O Administrador do sistema, o Gestor ou o Financeiro acessa a página
# "Cargos corporativos", conforme as permissões de consulta de seu perfil.

# O ator informa "Analista de Operações" no campo de pesquisa e seleciona
# "Pesquisar".

# O sistema apresenta o cargo correspondente entre os resultados.


# 🟠 [A2] - CONSULTAR DETALHES DO CARGO
# ---------------------------------------------------------------

# Como pré-condição, "Analista de Operações" está cadastrado.

# O ator executa [A1].

# O ator seleciona "Detalhes" no resultado do cargo.

# O sistema exibe a página "Detalhes do cargo corporativo" com nome,
# descrição, status e as seções "Cooperado associado" e
# "Histórico de atribuições".


# 🟠 [A3] - EDITAR CARGO CORPORATIVO
# ---------------------------------------------------------------

# Como pré-condição, "Analista de Operações" está cadastrado com os dados do
# fluxo principal.

# O Administrador do sistema ou o Gestor executa [A1].

# O ator seleciona "Editar" no resultado do cargo.

# O sistema exibe a página "Editar cargo corporativo" com os dados atuais e
# os botões "Salvar" e "Cancelar".

# O ator mantém o nome "Analista de Operações" do próprio registro e altera a
# descrição para "Analisa e acompanha as operações".

# O ator seleciona "Salvar". [A8][E1][E2][E3]

# O sistema valida e atualiza os dados. [RN1][RN3]

# O sistema exibe a mensagem "Cargo atualizado com sucesso".

# O ator pesquisa "Analista de Operações" e verifica a descrição atualizada e
# a preservação do nome e do status. A manutenção do próprio nome não é tratada
# como duplicidade. [RN3]


# 🟠 [A4] - CONSULTAR O COOPERADO ASSOCIADO
# ---------------------------------------------------------------

# Como pré-condição, o cargo "Supervisor" está associado à cooperada
# "Ana Martins" pelo vínculo ativo "V1".

# O ator pesquisa "Supervisor" e seleciona "Detalhes".

# O sistema exibe "Ana Martins" e o vínculo "V1" na seção
# "Cooperado associado". [RN4]


# 🟠 [A5] - CONSULTAR O HISTÓRICO DE ATRIBUIÇÕES
# ---------------------------------------------------------------

# Como pré-condição, o cargo "Supervisor" possui a desatribuição de
# "Bruno Lima" em "10/08/2025" e a atribuição de "Ana Martins" em
# "11/08/2025".

# O ator pesquisa "Supervisor", abre seus detalhes e seleciona
# "Histórico de atribuições".

# O sistema apresenta a desatribuição de "Bruno Lima" em "10/08/2025" e a
# atribuição de "Ana Martins" em "11/08/2025". [RN4]


# 🟠 [A6] - CONSULTAR CARGO SEM ASSOCIAÇÃO OU HISTÓRICO
# ---------------------------------------------------------------

# Como pré-condição, o cargo "Assistente" está cadastrado sem cooperado
# associado e sem atribuições ou desatribuições registradas.

# O ator pesquisa "Assistente" e seleciona "Detalhes".

# O sistema informa "Nenhum cooperado associado" na seção correspondente.

# O ator seleciona "Histórico de atribuições".

# O sistema informa "Nenhuma atribuição ou desatribuição encontrada". [RN4]


# 🟠 [A7] - INATIVAR E REATIVAR O CARGO
# ---------------------------------------------------------------

# Como pré-condição, o cargo "Supervisor" está "Ativo" e possui o vínculo
# ativo "V1" com "Ana Martins".

# O Administrador do sistema ou o Gestor pesquisa "Supervisor" e seleciona
# "Inativar".

# O sistema solicita confirmação, e o ator seleciona "Confirmar".

# O sistema altera o status do cargo para "Inativo" e exibe a mensagem
# "Status do cargo atualizado com sucesso". [RN5]

# O ator consulta os detalhes e verifica o status "Inativo" e o vínculo "V1"
# ainda existente e ativo. [RN5]

# O ator retorna à listagem, pesquisa "Supervisor" e seleciona "Ativar".

# O sistema solicita confirmação, e o ator seleciona "Confirmar".

# O sistema altera o status do cargo para "Ativo". [RN5]

# O ator consulta novamente os detalhes e verifica o status "Ativo" e o
# vínculo "V1" preservado.


# 🟠 [A8] - CANCELAR UMA OPERAÇÃO
# ---------------------------------------------------------------

# O Administrador do sistema ou o Gestor abre a página de cadastro ou edição
# de cargo corporativo.

# O ator altera um ou mais campos e seleciona "Cancelar" antes de salvar.

# O sistema retorna à página "Cargos corporativos" sem cadastrar um novo
# registro nem persistir as alterações feitas no formulário.


# 🟠 [A9] - PESQUISAR SEM CORRESPONDÊNCIA
# ---------------------------------------------------------------

# O ator acessa a página "Cargos corporativos", informa
# "Cargo Inexistente" no campo de pesquisa e seleciona "Pesquisar".

# O sistema apresenta a mensagem "Nenhum cargo encontrado" e não exibe
# registros na lista de resultados.


# 🔴 [E1] - NOME OBRIGATÓRIO AUSENTE
# ---------------------------------------------------------------

# No cadastro ou na edição, o ator deixa o campo "Nome" vazio e seleciona
# "Salvar".

# O sistema informa "Nome é obrigatório", não conclui a operação e preserva
# os dados existentes. [RN1]


# 🔴 [E2] - DESCRIÇÃO OBRIGATÓRIA AUSENTE
# ---------------------------------------------------------------

# No cadastro ou na edição, o ator deixa o campo "Descrição" vazio e seleciona
# "Salvar".

# O sistema informa "Descrição é obrigatória", não conclui a operação e
# preserva os dados existentes. [RN1]


# 🔴 [E3] - NOME DUPLICADO
# ---------------------------------------------------------------

# Como pré-condição, o cargo "Supervisor" está cadastrado.

# No cadastro ou na edição de outro cargo, o ator informa "Supervisor" no
# campo "Nome" e seleciona "Salvar".

# O sistema informa "Nome de cargo já cadastrado", não conclui a operação e
# preserva os cadastros existentes. [RN3]


# 🟣 [RN1] - CAMPOS OBRIGATÓRIOS
# ---------------------------------------------------------------

# Nome e descrição são obrigatórios.


# 🟣 [RN2] - STATUS INICIAL
# ---------------------------------------------------------------

# Todo cargo corporativo é cadastrado com status inicial "Ativo".


# 🟣 [RN3] - UNICIDADE DO NOME
# ---------------------------------------------------------------

# Não são permitidos cargos corporativos com nomes duplicados. Na edição, o
# próprio registro é desconsiderado na verificação de duplicidade. Essa regra
# não impede que diferentes cooperados possuam vínculos com o mesmo cargo.


# 🟣 [RN4] - ASSOCIAÇÃO ATUAL E HISTÓRICO
# ---------------------------------------------------------------

# A consulta detalhada apresenta o cooperado atualmente associado, quando
# houver, e o histórico de atribuições e desatribuições. Esse histórico não é
# uma auditoria de alterações cadastrais do cargo.


# 🟣 [RN5] - PRESERVAÇÃO DOS VÍNCULOS
# ---------------------------------------------------------------

# A alteração do status do cargo não encerra automaticamente os vínculos
# existentes.


# 🔵 [DR] - DADOS E RESULTADOS ESPERADOS
# ---------------------------------------------------------------

# Entrada principal: nome "Analista de Operações" e descrição
# "Analisa as operações".
# Saída principal: cargo persistido, disponível para consulta e com status
# inicial "Ativo".
# Saídas de validação: campos obrigatórios vazios e nomes duplicados são
# rejeitados sem modificar os registros existentes.
