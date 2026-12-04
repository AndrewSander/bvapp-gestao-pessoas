'''
UC003 - Manter usinas

Objetivo: Permitir a manutenção de usinas.

Requisitos:
- RF02015

Atores:
- Administrador do sistema
- Financeiro (consulta)
- Cooperado (consulta)

Responsável pela elaboração: Andrew Sander Felix de Aragão Pinheiro
'''

from selenium.webdriver.common.by import By

from functional_tests.base import FunctionalTestCase
from functional_tests.fixtures import (
    ASSOCIACAO_A1,
    RATEIO_R1,
    RATEIO_R2,
    USINA_AURORA,
    USINA_HORIZONTE,
    USINA_NASCENTE,
    copia,
    preparar_dados,
)


DADOS_AURORA = {
    "nome": "Usina Aurora",
    "logradouro": "Rua das Acácias",
    "numero": "120",
    "complemento": "Galpão A",
    "bairro": "Centro",
    "municipio": "Conde",
    "estado": "PB",
    "cep": "58322-000",
    "potencia_instalada": "75.5",
    "descricao": "Unidade solar de referência",
    "data_instalacao": "2024-03-15",
    "status": "ativo",
}

CAMPOS_OBRIGATORIOS = (
    "nome",
    "logradouro",
    "numero",
    "bairro",
    "municipio",
    "estado",
    "cep",
    "potencia_instalada",
    "status",
)


class ManterUsinasTest(FunctionalTestCase):
    def preparar(
        self,
        *,
        usinas=None,
        rateios=None,
        associacoes=None,
    ):
        preparar_dados(
            self.json_data_dir,
            usinas=usinas or [],
            rateios=rateios or [],
            associacoes=associacoes or [],
        )

    # 🟢 [FP] - FLUXO PRINCIPAL
    # ---------------------------------------------------------------

    def test_cadastrar_usina_com_todos_os_campos(self):
        self.preparar()
        self.selecionar_perfil("administrador")

        # O Administrador acessa "Usinas" e abre "Cadastrar usina".
        self.abrir_pagina("/usinas/", "Usinas")
        self.clicar("cadastrar-usina")
        self.assertEqual(
            self.browser.find_element(By.TAG_NAME, "h1").text,
            "Cadastrar usina",
        )

        # O sistema apresenta os campos cadastrais e os botões Salvar e Cancelar.
        for campo in DADOS_AURORA:
            self.browser.find_element(By.NAME, campo)
        self.browser.find_element(By.ID, "salvar")
        self.browser.find_element(By.ID, "cancelar")

        # O ator informa dados concretos e seleciona Salvar. [E1]-[E6]
        self.preencher_campos(DADOS_AURORA)
        self.clicar("salvar")

        # O sistema confirma o cadastro e exibe a usina ativa na listagem.
        self.assert_mensagem("Usina cadastrada com sucesso.")
        self.assert_texto_presente("Usina Aurora")
        self.assert_texto_presente("75,5 kW")
        self.assert_texto_presente("Ativa")

        # O ator abre os detalhes e confere os dados persistidos. [A2]
        self.clicar_acao("detalhar", 1)
        self.assert_texto_presente("Rua das Acácias, 120, Galpão A")
        self.assert_texto_presente("15/03/2024")

    # 🟠 [A1] - BUSCAR USINA
    # ---------------------------------------------------------------

    def test_buscar_usina_nos_perfis_de_consulta(self):
        for perfil in ("administrador", "financeiro", "cooperado"):
            with self.subTest(perfil=perfil):
                self.preparar(usinas=[USINA_AURORA, USINA_HORIZONTE])
                self.selecionar_perfil(perfil)

                # O ator pesquisa pelo nome da usina.
                self.abrir_pagina("/usinas/", "Usinas")
                self.pesquisar("Aurora")

                # O sistema apresenta somente os registros correspondentes.
                self.assert_texto_presente("Usina Aurora")
                self.assert_texto_ausente("Usina Horizonte")

    # 🟠 [A2] - CONSULTAR DETALHES
    # ---------------------------------------------------------------

    def test_consultar_detalhes_da_usina(self):
        self.preparar(usinas=[USINA_AURORA])
        self.selecionar_perfil("financeiro")

        # O ator abre os detalhes a partir da listagem.
        self.abrir_pagina("/usinas/", "Usinas")
        self.clicar_acao("detalhar", 1)

        # O sistema apresenta todos os dados da usina.
        for texto in (
            "Usina Aurora",
            "Rua das Acácias",
            "Conde",
            "58322-000",
            "75,5 kW",
            "Unidade solar de referência",
            "Ativa",
        ):
            self.assert_texto_presente(texto)

    # 🟠 [A3] - EDITAR USINA
    # ---------------------------------------------------------------

    def test_editar_usina_mantendo_o_proprio_nome_e_endereco(self):
        self.preparar(usinas=[USINA_AURORA])
        self.selecionar_perfil("administrador")

        # O ator abre a edição; manter nome e endereço do próprio registro não
        # deve provocar conflito de unicidade. [RN2]
        self.abrir_pagina("/usinas/1/editar/", "Editar usina")
        self.preencher_campos(
            {
                "nome": "Usina Aurora",
                "logradouro": "Rua das Acácias",
                "numero": "120",
                "complemento": "Galpão A",
                "bairro": "Centro",
                "municipio": "Conde",
                "estado": "PB",
                "cep": "58322-000",
                "potencia_instalada": "82.0",
                "descricao": "Descrição atualizada",
                "data_instalacao": "2024-03-15",
                "status": "ativo",
            }
        )
        self.clicar("salvar")

        # O sistema atualiza os campos alterados e preserva os demais.
        self.assert_mensagem("Usina atualizada com sucesso.")
        self.assert_texto_presente("82 kW")
        self.assert_texto_presente("Descrição atualizada")
        self.assert_texto_presente("Rua das Acácias, 120, Galpão A")

    # 🟠 [A4] - CONSULTAR RATEIOS ASSOCIADOS
    # ---------------------------------------------------------------

    def test_consultar_rateios_de_referencia_associados(self):
        # Rateios identificáveis são preparados diretamente como referência;
        # o teste não cadastra nem calcula rateios.
        self.preparar(
            usinas=[USINA_AURORA],
            rateios=[RATEIO_R1, RATEIO_R2],
        )
        self.selecionar_perfil("cooperado")

        # O ator abre os rateios da usina.
        self.abrir_pagina("/usinas/1/", "Usina Aurora")
        self.clicar("consultar-rateios")
        self.assertEqual(
            self.browser.find_element(By.TAG_NAME, "h1").text,
            "Rateios de Usina Aurora",
        )

        # O sistema apresenta os dois dados de referência preparados.
        self.assert_texto_presente("RAT-2025-001")
        self.assert_texto_presente("RAT-2025-002")
        self.assert_texto_presente("Ana Martins")

    # 🟠 [A5] - CONSULTAR USINA SEM RATEIOS
    # ---------------------------------------------------------------

    def test_consultar_usina_sem_rateios(self):
        self.preparar(usinas=[USINA_NASCENTE])
        self.selecionar_perfil("financeiro")

        # A usina foi preparada sem rateios associados.
        self.abrir_pagina("/usinas/3/rateios/", "Rateios de Usina Nascente")

        # O sistema apresenta um resultado vazio observável.
        self.assert_mensagem("Nenhum rateio associado.")
        self.assertEqual(
            len(self.browser.find_elements(By.CSS_SELECTOR, '[data-testid="rateio"]')),
            0,
        )

    # 🟠 [A6] - INATIVAR E REATIVAR
    # ---------------------------------------------------------------

    def test_inativar_e_reativar_preservando_rateios_e_associacoes(self):
        self.preparar(
            usinas=[USINA_AURORA],
            rateios=[RATEIO_R1, RATEIO_R2],
            associacoes=[ASSOCIACAO_A1],
        )
        self.selecionar_perfil("administrador")

        # O ator inativa a usina e confirma a operação.
        self.abrir_pagina("/usinas/", "Usinas")
        self.clicar_acao("alterar-status", 1)
        self.clicar("confirmar")
        self.assert_mensagem("Usina inativada com sucesso.")

        # A consulta continua disponível e preserva rateios e associações.
        self.abrir_pagina("/usinas/1/rateios/", "Rateios de Usina Aurora")
        self.assert_texto_presente("RAT-2025-001")
        self.assert_texto_presente("RAT-2025-002")
        self.abrir_pagina("/usinas/1/associacoes/", "Associações de Usina Aurora")
        self.assert_texto_presente("ASSOC-2025-001")

        # O ator reativa a usina; os mesmos vínculos permanecem consultáveis.
        self.abrir_pagina("/usinas/", "Usinas")
        self.clicar_acao("alterar-status", 1)
        self.clicar("confirmar")
        self.assert_mensagem("Usina reativada com sucesso.")
        self.abrir_pagina("/usinas/1/rateios/", "Rateios de Usina Aurora")
        self.assert_texto_presente("RAT-2025-001")
        self.abrir_pagina("/usinas/1/associacoes/", "Associações de Usina Aurora")
        self.assert_texto_presente("ASSOC-2025-001")

    # 🟠 [A7] - CANCELAR CADASTRO OU EDIÇÃO
    # ---------------------------------------------------------------

    def test_cancelar_cadastro_e_edicao_sem_persistir_alteracoes(self):
        casos = (
            ("cadastro", [], "/usinas/nova/", "Cadastrar usina"),
            ("edição", [USINA_AURORA], "/usinas/1/editar/", "Editar usina"),
        )
        for operacao, usinas, rota, titulo in casos:
            with self.subTest(operacao=operacao):
                self.preparar(usinas=usinas)
                self.selecionar_perfil("administrador")

                # O ator preenche ou altera o nome e seleciona Cancelar.
                self.abrir_pagina(rota, titulo)
                self.preencher_campos({"nome": "Usina Cancelada"})
                self.clicar("cancelar")

                # O sistema volta à listagem sem cadastrar nem alterar dados.
                self.assertEqual(
                    self.browser.find_element(By.TAG_NAME, "h1").text,
                    "Usinas",
                )
                self.assert_texto_ausente("Usina Cancelada")
                if operacao == "edição":
                    self.assert_texto_presente("Usina Aurora")

    # 🟠 [A8] - CADASTRAR SEM CAMPOS OPCIONAIS
    # ---------------------------------------------------------------

    def test_cadastrar_sem_complemento_descricao_e_data_de_instalacao(self):
        self.preparar()
        self.selecionar_perfil("administrador")

        # O ator preenche somente os campos obrigatórios. [RN1]
        dados = {
            chave: valor
            for chave, valor in DADOS_AURORA.items()
            if chave not in {"complemento", "descricao", "data_instalacao"}
        }
        self.abrir_pagina("/usinas/nova/", "Cadastrar usina")
        self.preencher_campos(dados)
        self.clicar("salvar")

        # O sistema aceita o cadastro sem os campos opcionais.
        self.assert_mensagem("Usina cadastrada com sucesso.")
        self.assert_texto_presente("Usina Aurora")

    # 🟠 [A9] - PESQUISA SEM CORRESPONDÊNCIA
    # ---------------------------------------------------------------

    def test_pesquisar_usina_sem_correspondencia(self):
        self.preparar(usinas=[USINA_AURORA])
        self.selecionar_perfil("cooperado")

        # O ator pesquisa por um nome inexistente.
        self.abrir_pagina("/usinas/", "Usinas")
        self.pesquisar("Usina Inexistente")

        # O sistema apresenta resultado vazio e uma mensagem observável.
        self.assert_mensagem("Nenhuma usina encontrada.")
        self.assertEqual(
            len(self.browser.find_elements(By.CSS_SELECTOR, '[data-testid="usina"]')),
            0,
        )

    # 🔴 [E1] - CAMPO OBRIGATÓRIO AUSENTE
    # ---------------------------------------------------------------

    def test_rejeitar_cada_campo_obrigatorio_omitido_no_cadastro_e_edicao(self):
        for operacao in ("cadastro", "edição"):
            for campo in CAMPOS_OBRIGATORIOS:
                with self.subTest(operacao=operacao, campo=campo):
                    # A pré-condição é restaurada para cada tentativa.
                    self.preparar(
                        usinas=[] if operacao == "cadastro" else [USINA_AURORA]
                    )
                    self.selecionar_perfil("administrador")
                    rota = (
                        "/usinas/nova/"
                        if operacao == "cadastro"
                        else "/usinas/1/editar/"
                    )
                    titulo = (
                        "Cadastrar usina"
                        if operacao == "cadastro"
                        else "Editar usina"
                    )
                    dados = dict(DADOS_AURORA)
                    dados[campo] = ""

                    # O ator omite individualmente um campo e tenta salvar.
                    self.abrir_pagina(rota, titulo)
                    self.preencher_campos(dados)
                    self.clicar("salvar")

                    # O sistema identifica o campo e não conclui a operação.
                    self.assert_mensagem(f"O campo {campo} é obrigatório.")
                    self.assertEqual(
                        self.browser.find_element(By.TAG_NAME, "h1").text,
                        titulo,
                    )

    # 🔴 [E2] - NOME DUPLICADO
    # ---------------------------------------------------------------

    def test_rejeitar_nome_duplicado_com_endereco_diferente(self):
        outra = copia(USINA_HORIZONTE, id=2, nome="Usina Aurora")
        for operacao in ("cadastro", "edição"):
            with self.subTest(operacao=operacao):
                usinas = [USINA_AURORA]
                if operacao == "edição":
                    usinas.append(USINA_HORIZONTE)
                self.preparar(usinas=usinas)
                self.selecionar_perfil("administrador")

                # O ator tenta usar o nome existente com endereço diferente.
                rota = "/usinas/nova/" if operacao == "cadastro" else "/usinas/2/editar/"
                titulo = "Cadastrar usina" if operacao == "cadastro" else "Editar usina"
                self.abrir_pagina(rota, titulo)
                self.preencher_campos(
                    {
                        "nome": outra["nome"],
                        "logradouro": outra["logradouro"],
                        "numero": outra["numero"],
                        "bairro": outra["bairro"],
                        "municipio": outra["municipio"],
                        "estado": outra["estado"],
                        "cep": outra["cep"],
                        "potencia_instalada": str(outra["potencia_instalada"]),
                        "status": outra["status"],
                    }
                )
                self.clicar("salvar")
                self.assert_mensagem("Já existe uma usina com este nome.")

    # 🔴 [E3] - ENDEREÇO DUPLICADO
    # ---------------------------------------------------------------

    def test_rejeitar_endereco_duplicado_com_nome_diferente(self):
        for operacao in ("cadastro", "edição"):
            with self.subTest(operacao=operacao):
                usinas = [USINA_AURORA]
                if operacao == "edição":
                    usinas.append(USINA_HORIZONTE)
                self.preparar(usinas=usinas)
                self.selecionar_perfil("administrador")

                # O ator usa outro nome, mas repete todo o endereço de Aurora.
                rota = "/usinas/nova/" if operacao == "cadastro" else "/usinas/2/editar/"
                titulo = "Cadastrar usina" if operacao == "cadastro" else "Editar usina"
                self.abrir_pagina(rota, titulo)
                dados = dict(DADOS_AURORA)
                dados["nome"] = "Usina de Nome Diferente"
                self.preencher_campos(dados)
                self.clicar("salvar")
                self.assert_mensagem("Já existe uma usina neste endereço.")

    # 🔴 [E4] - CEP INVÁLIDO
    # ---------------------------------------------------------------

    def test_rejeitar_cep_com_formato_invalido_ou_fora_do_catalogo(self):
        for operacao in ("cadastro", "edição"):
            for cep, mensagem in (
                ("58322000", "Informe o CEP no formato 00000-000."),
                ("99999-999", "CEP não encontrado no catálogo local."),
            ):
                with self.subTest(operacao=operacao, cep=cep):
                    self.preparar(
                        usinas=[] if operacao == "cadastro" else [USINA_AURORA]
                    )
                    self.selecionar_perfil("administrador")
                    rota = "/usinas/nova/" if operacao == "cadastro" else "/usinas/1/editar/"
                    titulo = "Cadastrar usina" if operacao == "cadastro" else "Editar usina"
                    dados = dict(DADOS_AURORA)
                    dados["cep"] = cep

                    # O ator tenta salvar um CEP inválido. [RN3]
                    self.abrir_pagina(rota, titulo)
                    self.preencher_campos(dados)
                    self.clicar("salvar")
                    self.assert_mensagem(mensagem)

    # 🔴 [E5] - POTÊNCIA IGUAL A ZERO
    # ---------------------------------------------------------------

    def test_rejeitar_potencia_igual_a_zero_no_cadastro_e_edicao(self):
        self._verificar_potencia_invalida("0")

    # 🔴 [E6] - POTÊNCIA NEGATIVA
    # ---------------------------------------------------------------

    def test_rejeitar_potencia_negativa_no_cadastro_e_edicao(self):
        self._verificar_potencia_invalida("-1")

    def _verificar_potencia_invalida(self, potencia):
        for operacao in ("cadastro", "edição"):
            with self.subTest(operacao=operacao, potencia=potencia):
                self.preparar(
                    usinas=[] if operacao == "cadastro" else [USINA_AURORA]
                )
                self.selecionar_perfil("administrador")
                rota = "/usinas/nova/" if operacao == "cadastro" else "/usinas/1/editar/"
                titulo = "Cadastrar usina" if operacao == "cadastro" else "Editar usina"
                dados = dict(DADOS_AURORA)
                dados["potencia_instalada"] = potencia

                # O ator tenta salvar uma potência que não é maior que zero.
                self.abrir_pagina(rota, titulo)
                self.preencher_campos(dados)
                self.clicar("salvar")
                self.assert_mensagem("A potência instalada deve ser maior que zero.")

    # 🟣 [RN1] - CAMPOS DA USINA
    # ---------------------------------------------------------------
    # Nome, logradouro, número, bairro, município, estado, CEP, potência e
    # status são obrigatórios. Complemento, descrição e data são opcionais.

    # 🟣 [RN2] - UNICIDADE INDEPENDENTE
    # ---------------------------------------------------------------
    # Nome e endereço não se repetem, independentemente um do outro; na edição,
    # o registro não conflita com seu próprio nome e endereço.

    # 🟣 [RN3] - CEP DETERMINÍSTICO
    # ---------------------------------------------------------------
    # O CEP deve ter o formato 00000-000 e pertencer ao catálogo local limitado.

    # 🟣 [RN4] - POTÊNCIA POSITIVA
    # ---------------------------------------------------------------
    # A potência instalada deve ser maior que zero.

    # 🔵 [DR] - DADOS E RESULTADOS ESPERADOS
    # ---------------------------------------------------------------
    # Usina Aurora usa CEP 58322-000. Rateios e associações são dados de
    # referência identificáveis, preparados diretamente nos JSON temporários.
