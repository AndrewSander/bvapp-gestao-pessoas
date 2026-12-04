'''
UC003 - Manter usinas

Objetivo: Permitir a manutenção dos dados cadastrais e do status de usinas.

Requisitos:
- RF02015

Atores:
- Administrador do sistema
- Financeiro (consulta)
- Cooperado (consulta)

Responsável pela elaboração: Andrew Sander Felix de Aragão Pinheiro
'''

# 🟢 [FP] - FLUXO PRINCIPAL
# ---------------------------------------------------------------

# O Administrador do sistema acessa a página "Usinas".

# O sistema exibe a listagem de usinas, o campo de pesquisa e as opções:
# - Botão "Pesquisar"
# - Botão "Cadastrar usina"

# O ator seleciona "Cadastrar usina".

# O sistema exibe a página "Cadastrar usina" contendo os campos:
# - Nome
# - Logradouro
# - Número
# - Complemento (opcional)
# - Bairro
# - Município
# - Estado
# - CEP
# - Potência instalada em kW
# - Status, com as opções "Ativo" e "Inativo"
# - Descrição (opcional)
# - Data de instalação (opcional)
# - Opções
# -- Botão "Salvar"
# -- Botão "Cancelar"

# O ator informa:
# - Nome: "Usina Solar Aurora"
# - Logradouro: "Rodovia PB-008"
# - Número: "10"
# - Complemento: "km 10"
# - Bairro: "Zona Rural"
# - Município: "Conde"
# - Estado: "PB"
# - CEP: "58322-000"
# - Potência instalada em kW: "500"
# - Status: "Ativo"
# - Descrição: "Unidade de geração solar"
# - Data de instalação: "20/06/2024"

# O ator seleciona "Salvar". [A7][E1][E2][E3][E4][E5][E6]

# O sistema valida os dados informados. [RN1][RN2][RN3]

# O sistema cadastra a usina e exibe a mensagem
# "Usina cadastrada com sucesso".

# O sistema retorna à página "Usinas".

# O ator verifica "Usina Solar Aurora", a potência "500 kW" e o status
# "Ativo" na listagem. [A1][A2][A3][A4][A5][A6][A8][A9]


# 🟠 [A1] - BUSCAR USINA
# ---------------------------------------------------------------

# Como pré-condição, "Usina Solar Aurora" está cadastrada.

# O Administrador do sistema, o Financeiro ou o Cooperado acessa a página
# "Usinas", conforme as permissões de consulta de seu perfil.

# O ator informa "Aurora" no campo de pesquisa e seleciona "Pesquisar".

# O sistema apresenta "Usina Solar Aurora" entre os resultados.


# 🟠 [A2] - CONSULTAR DETALHES DA USINA
# ---------------------------------------------------------------

# Como pré-condição, "Usina Solar Aurora" está cadastrada.

# O ator executa [A1].

# O ator seleciona "Detalhes" no resultado da usina.

# O sistema exibe a página "Detalhes da usina" com todos os dados cadastrados,
# inclusive descrição, data de instalação e status "Ativo".


# 🟠 [A3] - EDITAR USINA
# ---------------------------------------------------------------

# Como pré-condição, "Usina Solar Aurora" está cadastrada com os dados do
# fluxo principal.

# O Administrador do sistema executa [A1].

# O ator seleciona "Editar" no resultado da usina.

# O sistema exibe a página "Editar usina" com os dados atuais e os botões
# "Salvar" e "Cancelar".

# O ator altera a potência instalada para "550" e a descrição para
# "Unidade solar ampliada".

# O ator mantém o nome e todos os campos de endereço do próprio cadastro.

# O ator seleciona "Salvar". [A7][E1][E2][E3][E4][E5][E6]

# O sistema valida e atualiza os dados. [RN1][RN2][RN3]

# O sistema exibe a mensagem "Usina atualizada com sucesso".

# O ator executa [A2] e verifica "550 kW", a descrição atualizada e a
# preservação dos demais dados.


# 🟠 [A4] - CONSULTAR OS RATEIOS ASSOCIADOS
# ---------------------------------------------------------------

# Como pré-condição, "Usina Solar Horizonte" está cadastrada e possui os dados
# de referência previamente preparados:
# - Rateio "R1 - Cota residencial Ana Martins"
# - Rateio "R2 - Cota comercial Cooperativa Sol"

# O ator pesquisa "Usina Solar Horizonte" e seleciona "Detalhes".

# O sistema exibe a página "Detalhes da usina".

# O ator seleciona "Rateios associados".

# O sistema apresenta "R1 - Cota residencial Ana Martins" e
# "R2 - Cota comercial Cooperativa Sol" como rateios associados à usina, sem
# criar, calcular ou alterar rateios.

# O ator retorna aos detalhes e verifica que os dados da usina permanecem
# inalterados.


# 🟠 [A5] - CONSULTAR USINA SEM RATEIOS
# ---------------------------------------------------------------

# Como pré-condição, "Usina Solar Nascente" está cadastrada sem rateios
# associados.

# O ator pesquisa a usina, abre seus detalhes e seleciona
# "Rateios associados".

# O sistema exibe a mensagem "Nenhum rateio associado" e não apresenta
# registros na lista de rateios.


# 🟠 [A6] - INATIVAR E REATIVAR A USINA
# ---------------------------------------------------------------

# Como pré-condição, "Usina Solar Horizonte" está "Ativa" e possui os dados de
# referência previamente preparados:
# - Rateio "R1 - Cota residencial Ana Martins"
# - Rateio "R2 - Cota comercial Cooperativa Sol"
# - Associação "A1 - Ana Martins"

# O Administrador do sistema pesquisa a usina e seleciona "Inativar".

# O sistema solicita confirmação, e o ator seleciona "Confirmar".

# O sistema altera o status para "Inativo" e exibe a mensagem
# "Status da usina atualizado com sucesso". [RN4]

# O ator consulta os detalhes, os rateios e as associações da usina.

# O sistema apresenta o status "Inativo", os rateios "R1 - Cota residencial
# Ana Martins" e "R2 - Cota comercial Cooperativa Sol" e a associação
# "A1 - Ana Martins" preservados. [RN4]

# O ator retorna à listagem, pesquisa a usina e seleciona "Ativar".

# O sistema solicita confirmação, e o ator seleciona "Confirmar".

# O sistema altera o status para "Ativo". [RN4]

# O ator consulta novamente os detalhes e verifica o status "Ativo", os mesmos
# rateios e a associação "A1 - Ana Martins" preservados.


# 🟠 [A7] - CANCELAR UMA OPERAÇÃO
# ---------------------------------------------------------------

# O Administrador do sistema abre a página de cadastro ou edição de usina.

# O ator altera um ou mais campos e seleciona "Cancelar" antes de salvar.

# O sistema retorna à página "Usinas" sem cadastrar um novo registro nem
# persistir as alterações feitas no formulário.


# 🟠 [A8] - CADASTRAR SEM OS CAMPOS OPCIONAIS
# ---------------------------------------------------------------

# O Administrador do sistema abre a página "Cadastrar usina".

# O ator informa nome, logradouro, número, bairro, município, estado, CEP,
# potência instalada positiva e status com valores válidos e distintos dos
# cadastros existentes, deixa complemento, descrição e data de instalação
# vazios e seleciona "Salvar".

# O sistema valida e cadastra a usina. [RN1][RN2][RN3]

# O ator consulta os detalhes e verifica que complemento, descrição e data de
# instalação não foram informados.


# 🟠 [A9] - PESQUISAR SEM CORRESPONDÊNCIA
# ---------------------------------------------------------------

# O ator acessa a página "Usinas", informa "Usina Inexistente" no campo de
# pesquisa e seleciona "Pesquisar".

# O sistema apresenta a mensagem "Nenhuma usina encontrada" e não exibe
# registros na lista de resultados.


# 🔴 [E1] - CAMPO OBRIGATÓRIO NÃO PREENCHIDO
# ---------------------------------------------------------------

# Em tentativas independentes de cadastro e, quando o campo for editável, de
# edição, o Administrador do sistema omite individualmente cada um dos campos:
# - Nome
# - Logradouro
# - Número
# - Bairro
# - Município
# - Estado
# - CEP
# - Potência instalada em kW
# - Status

# Em cada tentativa, o ator seleciona "Salvar".

# O sistema identifica o campo omitido, informa que ele é obrigatório, não
# conclui a operação e preserva os dados existentes. [RN1]


# 🔴 [E2] - NOME DUPLICADO COM ENDEREÇO DIFERENTE
# ---------------------------------------------------------------

# Como pré-condição, "Usina Solar Horizonte" está cadastrada com:
# - Logradouro: "Rodovia PB-101"
# - Número: "20"
# - Complemento: "km 20"
# - Bairro: "Zona Rural"
# - Município: "Mamanguape"
# - Estado: "PB"
# - CEP: "58280-000"

# No cadastro ou na edição de outra usina, o Administrador do sistema informa
# o nome "Usina Solar Horizonte" e o endereço diferente:
# - Logradouro: "Rua do Sol"
# - Número: "50"
# - Complemento: vazio
# - Bairro: "Centro"
# - Município: "Patos"
# - Estado: "PB"
# - CEP: "58700-000"

# O ator seleciona "Salvar".

# O sistema informa "Nome de usina já cadastrado", não conclui a operação e
# preserva os cadastros existentes. [RN3]


# 🔴 [E3] - ENDEREÇO DUPLICADO COM NOME DIFERENTE
# ---------------------------------------------------------------

# Como pré-condição, "Usina Solar Horizonte" está cadastrada com os campos de
# endereço "Rodovia PB-101", "20", "km 20", "Zona Rural", "Mamanguape",
# "PB" e "58280-000".

# No cadastro ou na edição de outra usina, o Administrador do sistema informa
# o nome diferente "Usina Solar Poente" e os mesmos campos de endereço da
# usina existente.

# O ator seleciona "Salvar".

# O sistema informa "Endereço de usina já cadastrado", não conclui a operação
# e preserva os cadastros existentes. [RN3]


# 🔴 [E4] - CEP INVÁLIDO
# ---------------------------------------------------------------

# Em tentativas independentes de cadastro e edição, o Administrador do sistema
# informa "5832-00", que não possui o formato esperado, e "99999-999", que não
# pertence ao catálogo local de CEPs de referência.

# Em cada tentativa, o ator seleciona "Salvar".

# O sistema informa "CEP inválido", não conclui a operação e preserva os dados
# existentes. [RN2]


# 🔴 [E5] - POTÊNCIA IGUAL A ZERO
# ---------------------------------------------------------------

# No cadastro ou na edição, o Administrador do sistema informa "0" no campo
# "Potência instalada em kW" e seleciona "Salvar".

# O sistema informa "Potência instalada deve ser maior que zero", não conclui
# a operação e preserva os dados existentes. [RN2]


# 🔴 [E6] - POTÊNCIA NEGATIVA
# ---------------------------------------------------------------

# No cadastro ou na edição, o Administrador do sistema informa "-10" no campo
# "Potência instalada em kW" e seleciona "Salvar".

# O sistema informa "Potência instalada deve ser maior que zero", não conclui
# a operação e preserva os dados existentes. [RN2]


# 🟣 [RN1] - CAMPOS OBRIGATÓRIOS E OPCIONAIS
# ---------------------------------------------------------------

# Nome, logradouro, número, bairro, município, estado, CEP, potência instalada
# e status são obrigatórios. Complemento, descrição e data de instalação são
# opcionais.


# 🟣 [RN2] - VALIDAÇÃO DE CEP E POTÊNCIA
# ---------------------------------------------------------------

# O CEP deve seguir o formato "NNNNN-NNN" e pertencer ao catálogo local de CEPs
# de referência da aplicação didática. Os CEPs "58322-000", "58280-000" e
# "58700-000" são válidos nesse catálogo. A potência instalada deve ser maior
# que zero.


# 🟣 [RN3] - UNICIDADE DE NOME E ENDEREÇO
# ---------------------------------------------------------------

# O nome e o conjunto dos campos de endereço da usina são únicos,
# independentemente um do outro. Na edição, o próprio registro é desconsiderado
# na verificação de duplicidade, permitindo preservar seu nome e endereço.


# 🟣 [RN4] - PRESERVAÇÃO DE RATEIOS E ASSOCIAÇÕES
# ---------------------------------------------------------------

# A alteração do status da usina não modifica automaticamente seus rateios nem
# suas associações existentes.


# 🔵 [DR] - DADOS E RESULTADOS ESPERADOS
# ---------------------------------------------------------------

# Entrada principal: "Usina Solar Aurora", potência "500 kW", CEP válido e
# status "Ativo".
# Saída principal: usina persistida e disponível para consulta com os dados
# informados.
# Saídas de validação: operações inválidas são rejeitadas sem modificar os
# registros existentes.
