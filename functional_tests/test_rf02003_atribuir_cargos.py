'''
UC002 - Atribuir cargos a cooperados

Objetivo: Permitir a atribuição, a consulta e a substituição de cargos de cooperados.

Requisitos:
- RF02003

Atores:
- Administrador do sistema
- Gestor

Responsável pela elaboração: Andrew Sander Felix de Aragão Pinheiro
'''

# 🟢 [FP] - FLUXO PRINCIPAL
# ---------------------------------------------------------------

# Como pré-condições, a cooperada "Ana Martins" está cadastrada, não possui
# cargo ativo e o cargo corporativo "Analista" existe.

# O Administrador do sistema ou o Gestor acessa diretamente a página
# "Atribuição de cargos".

# O ator informa "Ana Martins" no campo de pesquisa e seleciona "Pesquisar".

# O sistema apresenta "Ana Martins" na listagem.

# O ator seleciona "Atribuir cargo" no registro da cooperada.

# O sistema exibe a página "Atribuir cargo" contendo:
# - Cooperado: "Ana Martins"
# - Campo de seleção pesquisável "Cargo corporativo"
# - Opções
# -- Botão "Confirmar atribuição"
# -- Botão "Cancelar"

# O ator pesquisa e seleciona o cargo "Analista". [E2]

# O ator seleciona "Confirmar atribuição". [A4][E1]

# O sistema valida a atribuição. [RN1][RN3]

# O sistema cria o vínculo ativo e exibe a mensagem
# "Cargo atribuído com sucesso".

# O ator seleciona "Cargos atribuídos" no registro de "Ana Martins".

# O sistema apresenta "Analista" com o status "Ativo". [A1][A2][A3]


# 🟠 [A1] - CONSULTAR OS CARGOS ATRIBUÍDOS
# ---------------------------------------------------------------

# Como pré-condição, "Ana Martins" está cadastrada e seus vínculos foram
# preparados previamente no estado esperado pela execução independente deste
# fluxo.

# O Administrador do sistema ou o Gestor acessa a página
# "Atribuição de cargos", pesquisa "Ana Martins" e seleciona
# "Cargos atribuídos".

# O sistema exibe a página "Cargos de Ana Martins" com os cargos atribuídos,
# seus status e as datas de atribuição e desatribuição disponíveis.

# O ator verifica que os vínculos, seus status e suas datas correspondem
# exatamente ao estado preparado para esta execução. [RN4]


# 🟠 [A2] - SUBSTITUIR O CARGO ATIVO
# ---------------------------------------------------------------

# Como pré-condições, "Ana Martins" possui vínculo ativo com "Analista" e o
# cargo corporativo "Supervisor" existe.

# O ator executa [A1].

# O ator seleciona "Substituir" no vínculo ativo com "Analista".

# O sistema exibe a página "Substituir cargo" com o campo de seleção
# pesquisável "Novo cargo" e os botões "Confirmar substituição" e "Cancelar".

# O ator pesquisa e seleciona "Supervisor". [E2]

# O ator seleciona "Confirmar substituição". [A4][E1]

# O sistema desativa o vínculo com "Analista", registra a data de
# desatribuição e cria o vínculo ativo com "Supervisor". [RN2][RN3]

# O sistema exibe a mensagem "Cargo substituído com sucesso".

# O ator consulta os cargos atribuídos e verifica:
# - "Supervisor" com o status "Ativo"
# - "Analista" com o status "Inativo"
# - Data de desatribuição registrada no vínculo com "Analista"
# - Um único vínculo ativo com "Supervisor", sem duplicação


# 🟠 [A3] - VERIFICAR O VÍNCULO ANTERIOR
# ---------------------------------------------------------------

# Como pré-condição independente, os dados de "Ana Martins" foram preparados
# diretamente com o vínculo "Analista" inativo, data de desatribuição
# "11/08/2025", e o vínculo "Supervisor" ativo.

# O ator executa [A1].

# O ator seleciona "Histórico de atribuições".

# O sistema apresenta o vínculo com "Analista" como "Inativo", acompanhado da
# data de desatribuição "11/08/2025", e o vínculo com "Supervisor" como
# "Ativo". [RN2][RN4]


# 🟠 [A4] - CANCELAR A ATRIBUIÇÃO OU SUBSTITUIÇÃO
# ---------------------------------------------------------------

# O ator abre a página "Atribuir cargo" ou "Substituir cargo" e seleciona um
# cargo.

# O ator seleciona "Cancelar" antes da confirmação.

# O sistema retorna à consulta dos cargos sem criar, desativar ou alterar
# vínculos.


# 🔴 [E1] - CARGO JÁ ATIVO
# ---------------------------------------------------------------

# Como pré-condição, "Ana Martins" possui vínculo ativo com "Analista".

# Em uma tentativa independente, o ator abre a atribuição, seleciona novamente
# "Analista" e seleciona "Confirmar atribuição".

# Em outra tentativa independente com a mesma pré-condição, o ator seleciona
# "Substituir" no vínculo com "Analista", escolhe "Analista" como novo cargo e
# seleciona "Confirmar substituição".

# Em cada tentativa, o sistema informa
# "Este cargo já está ativo para o cooperado", não cria outro vínculo, não
# registra desatribuição e preserva o vínculo ativo existente. [RN3]


# 🔴 [E2] - CARGO INEXISTENTE
# ---------------------------------------------------------------

# Na página de atribuição ou substituição, o ator informa
# "Cargo Inexistente" no campo de seleção pesquisável.

# O sistema informa "Nenhum cargo encontrado", não permite selecionar nem
# confirmar o cargo e não altera os vínculos existentes. [RN1]


# 🟣 [RN1] - EXISTÊNCIA DO CARGO CORPORATIVO
# ---------------------------------------------------------------

# Somente um cargo corporativo existente pode ser selecionado para atribuição
# ou substituição.


# 🟣 [RN2] - SUBSTITUIÇÃO DO VÍNCULO
# ---------------------------------------------------------------

# A substituição desativa o vínculo anterior, registra a data de
# desatribuição e cria o novo vínculo ativo.


# 🟣 [RN3] - IMPEDIMENTO DE ATRIBUIÇÃO REPETIDA
# ---------------------------------------------------------------

# Um cargo que já esteja ativo para o cooperado não pode ser atribuído
# novamente ao mesmo cooperado.


# 🟣 [RN4] - CONSULTA DOS CARGOS ATRIBUÍDOS
# ---------------------------------------------------------------

# A consulta apresenta os cargos atribuídos, a situação dos vínculos e as
# datas de atribuição e desatribuição disponíveis.


# 🔵 [DR] - DADOS E RESULTADOS ESPERADOS
# ---------------------------------------------------------------

# Entrada principal: cooperada "Ana Martins" e cargo existente "Analista".
# Saída principal: vínculo com "Analista" criado e apresentado como "Ativo".
# Saída da substituição: "Supervisor" ativo e vínculo anterior com "Analista"
# inativo, com a data de desatribuição registrada.
