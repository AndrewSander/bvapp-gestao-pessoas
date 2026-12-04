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

from selenium.webdriver.common.by import By

from functional_tests.base import FunctionalTestCase
from functional_tests.fixtures import (
    ATRIBUICAO_ANALISTA_ATIVA,
    CARGO_ANALISTA,
    COOPERADO_ANA,
    COOPERADO_BRUNO,
    COOPERADO_CARLOS,
    copia,
    preparar_dados,
)


DADOS_ANA = {
    "nome": "Ana Martins",
    "data_nascimento": "1990-04-15",
    "nacionalidade": "brasileira",
    "estado_civil": "solteira",
    "cpf": "529.982.247-25",
    "rg": "1234567",
    "orgao_expedidor": "SSP/PB",
    "profissao": "engenheira",
    "logradouro": "Rua das Flores",
    "numero": "100",
    "complemento": "Apartamento 201",
    "bairro": "Centro",
    "municipio": "João Pessoa",
    "estado": "PB",
    "cep": "58000-000",
    "cota": "10",
    "telefone": "(83) 99999-0001",
    "email": "ana.martins@example.com",
    "data_ingresso": "2024-03-10",
    "status": "ativo",
}

CAMPOS_OBRIGATORIOS = {
    "nome": "Nome",
    "data_nascimento": "Data de nascimento",
    "nacionalidade": "Nacionalidade",
    "estado_civil": "Estado civil",
    "cpf": "CPF",
    "profissao": "Profissão",
    "logradouro": "Logradouro",
    "numero": "Número",
    "bairro": "Bairro",
    "municipio": "Município",
    "estado": "Estado",
    "cep": "CEP",
    "cota": "Cota",
    "telefone": "Telefone",
    "email": "Email",
    "data_ingresso": "Data de ingresso",
    "status": "Status",
}


class ManterCooperadosTest(FunctionalTestCase):
    def preparar(self, cooperados=(), cargos=(), atribuicoes=()):
        preparar_dados(
            self.json_data_dir,
            cooperados=list(cooperados),
            cargos=list(cargos),
            atribuicoes=list(atribuicoes),
        )

    def abrir_lista(self, perfil="administrador"):
        self.selecionar_perfil(perfil)
        self.abrir_pagina("/cooperados/", "Cooperados")

    # 🟢 [FP] - FLUXO PRINCIPAL
    # -----------------------------------------------------------

    def test_cadastrar_cooperado_com_todos_os_campos(self):
        # O Administrador acessa a listagem de cooperados sem dados prévios.
        self.preparar()
        self.abrir_lista()

        # O sistema oferece pesquisa e a opção de cadastro.
        self.browser.find_element(By.NAME, "pesquisa")
        self.clicar("cadastrar-cooperado")

        # O sistema apresenta o formulário completo.
        self.assertEqual(
            self.browser.find_element(By.TAG_NAME, "h1").text,
            "Cadastrar cooperado",
        )
        for campo in (*DADOS_ANA, "salvar", "cancelar"):
            seletor = By.NAME if campo in DADOS_ANA else By.ID
            self.browser.find_element(seletor, campo)

        # O ator informa todos os dados e salva. [RN1][RN2][RN3][RN5]
        self.preencher_campos(DADOS_ANA)
        self.clicar("salvar")

        # O sistema confirma e apresenta Ana ativa na listagem. [DR]
        self.assert_mensagem("Cooperado cadastrado com sucesso")
        linha = self.registro(1)
        self.assertIn("Ana Martins", linha.text)
        self.assertIn("529.982.247-25", linha.text)
        self.assertIn("Ativo", linha.text)

    # 🟠 [A1] - BUSCAR COOPERADO
    # -----------------------------------------------------------

    def test_buscar_cooperado_por_nome_e_cpf_nos_perfis_de_consulta(self):
        # Cada perfil inicia com Ana preparada diretamente no JSON temporário.
        for perfil in ("administrador", "financeiro", "tecnico"):
            with self.subTest(perfil=perfil):
                self.preparar(cooperados=[COOPERADO_ANA])
                self.abrir_lista(perfil)

                # O ator pesquisa pelo nome e encontra Ana.
                self.pesquisar("Ana Martins")
                self.assertIn("Ana Martins", self.registro(1).text)

                # O ator pesquisa pelo CPF e encontra o mesmo cadastro.
                self.pesquisar("529.982.247-25")
                self.assertIn("Ana Martins", self.registro(1).text)

    # 🟠 [A2] - CONSULTAR DETALHES DO COOPERADO
    # -----------------------------------------------------------

    def test_consultar_detalhes_do_cooperado(self):
        # Ana existe antes da execução independente.
        self.preparar(cooperados=[COOPERADO_ANA])
        self.abrir_lista("financeiro")
        self.pesquisar("Ana Martins")

        # O ator abre os detalhes.
        self.clicar_acao("detalhes", 1)

        # O sistema apresenta todos os dados observáveis.
        self.assertEqual(
            self.browser.find_element(By.TAG_NAME, "h1").text,
            "Detalhes do cooperado",
        )
        for texto in (
            "Ana Martins",
            "1234567",
            "SSP/PB",
            "Rua das Flores",
            "Apartamento 201",
            "Ativo",
        ):
            self.assert_texto_presente(texto)

    # 🟠 [A3] - EDITAR COOPERADO
    # -----------------------------------------------------------

    def test_editar_cooperado_e_preservar_os_demais_campos(self):
        # Ana é preparada com os dados originais.
        self.preparar(cooperados=[COOPERADO_ANA])
        self.abrir_lista()
        self.pesquisar("Ana Martins")
        self.clicar_acao("editar", 1)

        # O ator altera três campos e mantém o próprio CPF.
        self.preencher_campos(
            {
                "profissao": "engenheira de operações",
                "telefone": "(83) 99999-0002",
                "email": "ana.atualizada@example.com",
                "cpf": "529.982.247-25",
            }
        )
        self.clicar("salvar")

        # O sistema atualiza sem conflito consigo mesmo. [RN2]
        self.assert_mensagem("Cooperado atualizado com sucesso")
        self.abrir_pagina("/cooperados/1/", "Detalhes do cooperado")
        for texto in (
            "engenheira de operações",
            "(83) 99999-0002",
            "ana.atualizada@example.com",
            "529.982.247-25",
            "Rua das Flores",
            "1234567",
        ):
            self.assert_texto_presente(texto)

    # 🟠 [A4] - EXCLUIR LOGICAMENTE O COOPERADO
    # -----------------------------------------------------------

    def test_excluir_logicamente_e_ocultar_das_consultas_usuais(self):
        # Carlos está visível antes da exclusão.
        self.preparar(cooperados=[COOPERADO_CARLOS])
        self.abrir_lista()
        self.pesquisar("Carlos Souza")
        self.assertIn("Carlos Souza", self.registro(3).text)

        # O Administrador solicita e confirma a exclusão lógica. [RN4]
        self.clicar_acao("excluir", 3)
        self.assertEqual(
            self.browser.find_element(By.TAG_NAME, "h1").text,
            "Excluir cooperado",
        )
        self.clicar("confirmar")
        self.assert_mensagem("Cooperado excluído com sucesso")

        # O registro deixa de aparecer na pesquisa usual.
        self.pesquisar("Carlos Souza")
        self.assert_mensagem("Nenhum cooperado encontrado")
        self.assert_texto_ausente("Carlos Souza")

    # 🟠 [A5] - INATIVAR E REATIVAR O COOPERADO
    # -----------------------------------------------------------

    def test_inativar_e_reativar_preservando_vinculo_existente(self):
        # Ana está ativa e possui o vínculo V1 com Analista.
        self.preparar(
            cooperados=[COOPERADO_ANA],
            cargos=[CARGO_ANALISTA],
            atribuicoes=[ATRIBUICAO_ANALISTA_ATIVA],
        )
        self.abrir_lista()

        # O Administrador inativa Ana.
        self.clicar_acao("inativar", 1)
        self.clicar("confirmar")
        self.assert_mensagem("Status do cooperado atualizado com sucesso")

        # O status muda, mas o vínculo V1 permanece ativo.
        self.abrir_pagina("/cooperados/1/", "Detalhes do cooperado")
        self.assert_texto_presente("Inativo")
        self.assert_texto_presente("V1")
        self.assert_texto_presente("Analista")

        # O Administrador reativa Ana e o vínculo continua preservado.
        self.abrir_pagina("/cooperados/", "Cooperados")
        self.clicar_acao("ativar", 1)
        self.clicar("confirmar")
        self.abrir_pagina("/cooperados/1/", "Detalhes do cooperado")
        self.assert_texto_presente("Ativo")
        self.assert_texto_presente("V1")

    # 🟠 [A6] - CANCELAR UMA OPERAÇÃO
    # -----------------------------------------------------------

    def test_cancelar_cadastro_e_edicao_sem_persistir(self):
        for operacao in ("cadastro", "edicao"):
            with self.subTest(operacao=operacao):
                self.preparar(
                    cooperados=[] if operacao == "cadastro" else [COOPERADO_ANA]
                )
                self.selecionar_perfil("administrador")
                rota = "/cooperados/novo/" if operacao == "cadastro" else "/cooperados/1/editar/"
                titulo = "Cadastrar cooperado" if operacao == "cadastro" else "Editar cooperado"
                self.abrir_pagina(rota, titulo)

                # O ator altera o formulário e cancela.
                campo = "nome" if operacao == "cadastro" else "profissao"
                valor = "Cadastro cancelado" if operacao == "cadastro" else "profissão cancelada"
                self.preencher_campos({campo: valor})
                self.clicar("cancelar")

                # A listagem reaparece sem a alteração.
                self.assertEqual(
                    self.browser.find_element(By.TAG_NAME, "h1").text,
                    "Cooperados",
                )
                self.assert_texto_ausente(valor)

    # 🟠 [A7] - CADASTRAR SEM OS CAMPOS OPCIONAIS
    # -----------------------------------------------------------

    def test_cadastrar_cooperado_sem_campos_opcionais(self):
        self.preparar()
        self.selecionar_perfil("administrador")
        self.abrir_pagina("/cooperados/novo/", "Cadastrar cooperado")

        # O ator informa somente os campos obrigatórios.
        dados = {
            **DADOS_ANA,
            "nome": "Beatriz Alves",
            "cpf": "123.456.789-09",
            "email": "beatriz.alves@example.com",
            "rg": "",
            "orgao_expedidor": "",
            "complemento": "",
        }
        self.preencher_campos(dados)
        self.clicar("salvar")

        # O cadastro é aceito e os opcionais permanecem vazios. [RN1]
        self.assert_mensagem("Cooperado cadastrado com sucesso")
        self.abrir_pagina("/cooperados/1/", "Detalhes do cooperado")
        self.assert_texto_presente("Beatriz Alves")
        self.assert_texto_ausente("Apartamento 201")
        self.assert_texto_ausente("SSP/PB")

    # 🟠 [A8] - PESQUISAR SEM CORRESPONDÊNCIA
    # -----------------------------------------------------------

    def test_pesquisar_cooperado_sem_correspondencia(self):
        self.preparar(cooperados=[COOPERADO_ANA])
        self.abrir_lista("tecnico")

        # O ator pesquisa uma pessoa inexistente.
        self.pesquisar("Pessoa Inexistente")

        # O sistema apresenta resultado vazio observável.
        self.assert_mensagem("Nenhum cooperado encontrado")
        self.assertEqual(
            self.browser.find_elements(By.CSS_SELECTOR, '[data-testid="registro"]'),
            [],
        )

    # 🔴 [E1] - CAMPO OBRIGATÓRIO NÃO PREENCHIDO
    # -----------------------------------------------------------

    def test_rejeitar_cada_campo_obrigatorio_ausente(self):
        for operacao in ("cadastro", "edicao"):
            for campo, rotulo in CAMPOS_OBRIGATORIOS.items():
                with self.subTest(operacao=operacao, campo=campo):
                    # Cada variação restaura sua própria pré-condição.
                    cooperados = [] if operacao == "cadastro" else [COOPERADO_ANA]
                    self.preparar(cooperados=cooperados)
                    self.selecionar_perfil("administrador")
                    rota = "/cooperados/novo/" if operacao == "cadastro" else "/cooperados/1/editar/"
                    titulo = "Cadastrar cooperado" if operacao == "cadastro" else "Editar cooperado"
                    self.abrir_pagina(rota, titulo)

                    # O ator omite exatamente um campo e salva. [RN1]
                    dados = dict(DADOS_ANA)
                    dados[campo] = ""
                    self.preencher_campos(dados)
                    self.clicar("salvar")

                    # A mensagem identifica o campo sem concluir a operação.
                    mensagem = self.browser.find_element(
                        By.CSS_SELECTOR, '[data-testid="mensagem"]'
                    ).text
                    self.assertIn(rotulo, mensagem)
                    self.assertIn("obrigat", mensagem.lower())

    # 🔴 [E2] - CPF DUPLICADO
    # -----------------------------------------------------------

    def test_rejeitar_cpf_duplicado_e_aceitar_o_proprio_cpf(self):
        for operacao in ("cadastro", "edicao"):
            with self.subTest(operacao=operacao):
                self.preparar(cooperados=[COOPERADO_BRUNO, COOPERADO_CARLOS])
                self.selecionar_perfil("administrador")
                rota = "/cooperados/novo/" if operacao == "cadastro" else "/cooperados/3/editar/"
                titulo = "Cadastrar cooperado" if operacao == "cadastro" else "Editar cooperado"
                self.abrir_pagina(rota, titulo)
                dados = dict(DADOS_ANA) if operacao == "cadastro" else {}
                dados["cpf"] = "987.654.321-00"
                self.preencher_campos(dados)
                self.clicar("salvar")
                self.assert_mensagem("CPF já cadastrado")

        # Editar Bruno mantendo seu próprio CPF não é duplicidade. [RN2]
        self.preparar(cooperados=[COOPERADO_BRUNO])
        self.selecionar_perfil("administrador")
        self.abrir_pagina("/cooperados/2/editar/", "Editar cooperado")
        self.preencher_campos(
            {"cpf": "987.654.321-00", "profissao": "analista sênior"}
        )
        self.clicar("salvar")
        self.assert_mensagem("Cooperado atualizado com sucesso")

    # 🔴 [E3] - EMAIL DUPLICADO
    # -----------------------------------------------------------

    def test_rejeitar_email_duplicado_e_aceitar_o_proprio_email(self):
        for operacao in ("cadastro", "edicao"):
            with self.subTest(operacao=operacao):
                self.preparar(cooperados=[COOPERADO_BRUNO, COOPERADO_CARLOS])
                self.selecionar_perfil("administrador")
                rota = "/cooperados/novo/" if operacao == "cadastro" else "/cooperados/3/editar/"
                titulo = "Cadastrar cooperado" if operacao == "cadastro" else "Editar cooperado"
                self.abrir_pagina(rota, titulo)
                dados = dict(DADOS_ANA) if operacao == "cadastro" else {}
                dados["email"] = "bruno.lima@example.com"
                self.preencher_campos(dados)
                self.clicar("salvar")
                self.assert_mensagem("Email já cadastrado")

        # Editar Bruno mantendo seu próprio email é permitido. [RN2]
        self.preparar(cooperados=[COOPERADO_BRUNO])
        self.selecionar_perfil("administrador")
        self.abrir_pagina("/cooperados/2/editar/", "Editar cooperado")
        self.preencher_campos(
            {"email": "bruno.lima@example.com", "telefone": "(83) 98888-0000"}
        )
        self.clicar("salvar")
        self.assert_mensagem("Cooperado atualizado com sucesso")

    # 🔴 [E4] - DATA DE NASCIMENTO FUTURA
    # -----------------------------------------------------------

    def test_rejeitar_data_de_nascimento_futura(self):
        for operacao in ("cadastro", "edicao"):
            with self.subTest(operacao=operacao):
                self.preparar(cooperados=[] if operacao == "cadastro" else [COOPERADO_ANA])
                self.selecionar_perfil("administrador")
                rota = "/cooperados/novo/" if operacao == "cadastro" else "/cooperados/1/editar/"
                titulo = "Cadastrar cooperado" if operacao == "cadastro" else "Editar cooperado"
                self.abrir_pagina(rota, titulo)
                dados = dict(DADOS_ANA) if operacao == "cadastro" else {}
                dados["data_nascimento"] = "2090-04-15"
                self.preencher_campos(dados)
                self.clicar("salvar")
                self.assert_mensagem("Data de nascimento não pode ser futura")

    # 🔴 [E5] - CEP INVÁLIDO
    # -----------------------------------------------------------

    def test_rejeitar_cep_com_formato_invalido_ou_ausente_do_catalogo(self):
        for operacao in ("cadastro", "edicao"):
            for cep in ("5800-00", "99999-999"):
                with self.subTest(operacao=operacao, cep=cep):
                    self.preparar(cooperados=[] if operacao == "cadastro" else [COOPERADO_ANA])
                    self.selecionar_perfil("administrador")
                    rota = "/cooperados/novo/" if operacao == "cadastro" else "/cooperados/1/editar/"
                    titulo = "Cadastrar cooperado" if operacao == "cadastro" else "Editar cooperado"
                    self.abrir_pagina(rota, titulo)
                    dados = dict(DADOS_ANA) if operacao == "cadastro" else {}
                    dados["cep"] = cep
                    self.preencher_campos(dados)
                    self.clicar("salvar")
                    self.assert_mensagem("CEP inválido")


# 🟣 [RN1] - CAMPOS OBRIGATÓRIOS E OPCIONAIS
# -----------------------------------------------------------
# Os campos obrigatórios e opcionais seguem o RF02002.

# 🟣 [RN2] - UNICIDADE DE CPF E EMAIL
# -----------------------------------------------------------
# CPF e email são únicos, desconsiderando o próprio registro na edição.

# 🟣 [RN3] - DATA DE NASCIMENTO E CEP
# -----------------------------------------------------------
# A data de nascimento não é futura e o CEP pertence ao catálogo local.

# 🟣 [RN4] - EXCLUSÃO LÓGICA
# -----------------------------------------------------------
# A exclusão lógica é distinta da inativação.

# 🟣 [RN5] - PRESERVAÇÃO DE VÍNCULOS
# -----------------------------------------------------------
# O status pode ser ativo ou inativo sem encerrar vínculos existentes.

# 🔵 [DR] - DADOS E RESULTADOS ESPERADOS
# -----------------------------------------------------------
# Dados válidos são persistidos e observáveis; operações inválidas preservam
# os registros preparados para cada teste independente.
