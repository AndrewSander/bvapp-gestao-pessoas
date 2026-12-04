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

from selenium.webdriver.common.by import By

from functional_tests.base import FunctionalTestCase
from functional_tests.fixtures import (
    ATRIBUICAO_BRUNO_INATIVA,
    ATRIBUICAO_BRUNO_SUPERVISOR,
    ATRIBUICAO_SUPERVISOR_ATIVA,
    CARGO_ANALISTA,
    CARGO_ASSISTENTE,
    CARGO_SUPERVISOR,
    COOPERADO_ANA,
    COOPERADO_BRUNO,
    preparar_dados,
)


class ManterCargosCorporativosTest(FunctionalTestCase):
    def preparar(self, *, cargos=None, cooperados=None, atribuicoes=None):
        preparar_dados(
            self.json_data_dir,
            cargos=cargos or [],
            cooperados=cooperados or [],
            atribuicoes=atribuicoes or [],
        )

    # 🟢 [FP] - FLUXO PRINCIPAL
    # ---------------------------------------------------------------

    def test_cadastrar_cargo_com_status_ativo_por_padrao(self):
        for perfil in ("administrador", "gestor"):
            with self.subTest(perfil=perfil):
                self.preparar()
                self.selecionar_perfil(perfil)

                # O ator acessa a listagem e abre o cadastro.
                self.abrir_pagina("/cargos/", "Cargos corporativos")
                self.clicar("cadastrar-cargo")
                self.assertEqual(
                    self.browser.find_element(By.TAG_NAME, "h1").text,
                    "Cadastrar cargo corporativo",
                )

                # O formulário apresenta nome, descrição, Salvar e Cancelar.
                self.browser.find_element(By.NAME, "nome")
                self.browser.find_element(By.NAME, "descricao")
                self.browser.find_element(By.ID, "salvar")
                self.browser.find_element(By.ID, "cancelar")

                # O ator informa os dados e salva. [A8][E1][E2][E3]
                self.preencher_campos(
                    {
                        "nome": "Analista de Operações",
                        "descricao": "Analisa as operações",
                    }
                )
                self.clicar("salvar")

                # O sistema cadastra com status Ativo por padrão. [RN1][RN2]
                self.assert_mensagem("Cargo cadastrado com sucesso.")
                linha = self.registro(1)
                self.assertIn("Analista de Operações", linha.text)
                self.assertIn("Ativo", linha.text)

    # 🟠 [A1] - BUSCAR CARGO PELO NOME
    # ---------------------------------------------------------------

    def test_buscar_cargo_pelo_nome_nos_perfis_de_consulta(self):
        for perfil in ("administrador", "gestor", "financeiro"):
            with self.subTest(perfil=perfil):
                self.preparar(cargos=[CARGO_ANALISTA, CARGO_SUPERVISOR])
                self.selecionar_perfil(perfil)

                # O ator pesquisa pelo nome do cargo.
                self.abrir_pagina("/cargos/", "Cargos corporativos")
                self.pesquisar("Analista")

                # O sistema apresenta apenas o cargo correspondente.
                self.assert_texto_presente("Analista")
                self.assert_texto_ausente("Supervisor")

    # 🟠 [A2] - CONSULTAR DETALHES DO CARGO
    # ---------------------------------------------------------------

    def test_consultar_detalhes_do_cargo(self):
        self.preparar(cargos=[CARGO_ANALISTA])
        self.selecionar_perfil("financeiro")

        # O ator abre os detalhes do cargo pesquisado.
        self.abrir_pagina("/cargos/", "Cargos corporativos")
        self.pesquisar("Analista")
        self.clicar_acao("detalhar", 1)

        # O sistema exibe dados, associados e histórico.
        self.assertEqual(
            self.browser.find_element(By.TAG_NAME, "h1").text,
            "Detalhes do cargo corporativo",
        )
        self.assert_texto_presente("Analista")
        self.assert_texto_presente("Analisa as operações")
        self.assert_texto_presente("Ativo")
        self.assert_texto_presente("Cooperados associados")
        self.assert_texto_presente("Histórico de atribuições")

    # 🟠 [A3] - EDITAR CARGO CORPORATIVO
    # ---------------------------------------------------------------

    def test_editar_descricao_mantendo_nome_e_editar_nome_validamente(self):
        casos = (
            (
                "descrição",
                "Analista",
                "Analisa e acompanha as operações",
            ),
            ("nome", "Analista de Operações", "Analisa as operações"),
        )
        for alteracao, nome, descricao in casos:
            with self.subTest(alteracao=alteracao):
                self.preparar(cargos=[CARGO_ANALISTA])
                self.selecionar_perfil("administrador")

                # O ator edita o cargo; manter o próprio nome não conflita com
                # sua própria unicidade. [RN3]
                self.abrir_pagina("/cargos/1/editar/", "Editar cargo corporativo")
                self.preencher_campos({"nome": nome, "descricao": descricao})
                self.clicar("salvar")

                # O sistema confirma e apresenta os dados atualizados.
                self.assert_mensagem("Cargo atualizado com sucesso.")
                self.assert_texto_presente(nome)
                self.assert_texto_presente(descricao)
                self.assert_texto_presente("Ativo")

    # 🟠 [A4] - CONSULTAR COOPERADOS ASSOCIADOS
    # ---------------------------------------------------------------

    def test_consultar_multiplos_cooperados_associados_ao_mesmo_cargo(self):
        # Supervisor possui vínculos ativos independentes com Ana e Bruno; não
        # existe exclusividade global do cargo.
        self.preparar(
            cargos=[CARGO_SUPERVISOR],
            cooperados=[COOPERADO_ANA, COOPERADO_BRUNO],
            atribuicoes=[
                ATRIBUICAO_SUPERVISOR_ATIVA,
                ATRIBUICAO_BRUNO_SUPERVISOR,
            ],
        )
        self.selecionar_perfil("financeiro")

        # O ator consulta os detalhes do Supervisor.
        self.abrir_pagina("/cargos/2/", "Detalhes do cargo corporativo")

        # O sistema apresenta ambos os associados e seus vínculos.
        self.assert_texto_presente("Ana Martins")
        self.assert_texto_presente("V2")
        self.assert_texto_presente("Bruno Lima")
        self.assert_texto_presente("V3")

    # 🟠 [A5] - CONSULTAR HISTÓRICO DE ATRIBUIÇÕES
    # ---------------------------------------------------------------

    def test_consultar_historico_de_atribuicoes_e_desatribuicoes(self):
        self.preparar(
            cargos=[CARGO_SUPERVISOR],
            cooperados=[COOPERADO_ANA, COOPERADO_BRUNO],
            atribuicoes=[
                ATRIBUICAO_BRUNO_INATIVA,
                ATRIBUICAO_SUPERVISOR_ATIVA,
            ],
        )
        self.selecionar_perfil("financeiro")

        # O ator abre o histórico do cargo.
        self.abrir_pagina("/cargos/2/", "Detalhes do cargo corporativo")
        self.clicar("consultar-historico")
        self.assertEqual(
            self.browser.find_element(By.TAG_NAME, "h1").text,
            "Histórico de atribuições de Supervisor",
        )

        # O histórico apresenta a desatribuição e a atribuição preparadas.
        self.assert_texto_presente("Bruno Lima")
        self.assert_texto_presente("10/08/2025")
        self.assert_texto_presente("Ana Martins")
        self.assert_texto_presente("11/08/2025")

    # 🟠 [A6] - CONSULTAR CARGO SEM ASSOCIAÇÃO OU HISTÓRICO
    # ---------------------------------------------------------------

    def test_consultar_cargo_sem_associacao_ou_historico(self):
        self.preparar(cargos=[CARGO_ASSISTENTE])
        self.selecionar_perfil("financeiro")

        # O cargo Assistente não possui qualquer vínculo preparado.
        self.abrir_pagina("/cargos/3/", "Detalhes do cargo corporativo")
        self.assert_mensagem("Nenhum cooperado associado.")

        # A consulta do histórico também apresenta resultado vazio observável.
        self.clicar("consultar-historico")
        self.assert_mensagem("Nenhuma atribuição ou desatribuição encontrada.")

    # 🟠 [A7] - INATIVAR E REATIVAR O CARGO
    # ---------------------------------------------------------------

    def test_inativar_e_reativar_preservando_vinculos_existentes(self):
        for perfil in ("administrador", "gestor"):
            with self.subTest(perfil=perfil):
                self.preparar(
                    cargos=[CARGO_SUPERVISOR],
                    cooperados=[COOPERADO_ANA, COOPERADO_BRUNO],
                    atribuicoes=[
                        ATRIBUICAO_SUPERVISOR_ATIVA,
                        ATRIBUICAO_BRUNO_SUPERVISOR,
                    ],
                )
                self.selecionar_perfil(perfil)

                # O ator inativa o Supervisor e confirma.
                self.abrir_pagina("/cargos/", "Cargos corporativos")
                self.clicar_acao("alterar-status", 2)
                self.clicar("confirmar")
                self.assert_mensagem("Status do cargo atualizado com sucesso.")

                # O cargo fica inativo e os dois vínculos continuam ativos.
                self.abrir_pagina("/cargos/2/", "Detalhes do cargo corporativo")
                self.assert_texto_presente("Inativo")
                self.assertEqual(
                    len(
                        self.browser.find_elements(
                            By.CSS_SELECTOR,
                            '[data-testid="vinculo"][data-ativo="true"]',
                        )
                    ),
                    2,
                )

                # O ator reativa o cargo; os mesmos vínculos permanecem.
                self.abrir_pagina("/cargos/", "Cargos corporativos")
                self.clicar_acao("alterar-status", 2)
                self.clicar("confirmar")
                self.abrir_pagina("/cargos/2/", "Detalhes do cargo corporativo")
                self.assert_texto_presente("Ativo")
                self.assertEqual(
                    len(
                        self.browser.find_elements(
                            By.CSS_SELECTOR,
                            '[data-testid="vinculo"][data-ativo="true"]',
                        )
                    ),
                    2,
                )

    # 🟠 [A8] - CANCELAR UMA OPERAÇÃO
    # ---------------------------------------------------------------

    def test_cancelar_cadastro_e_edicao_sem_persistir_alteracoes(self):
        casos = (
            ("cadastro", [], "/cargos/novo/", "Cadastrar cargo corporativo"),
            (
                "edição",
                [CARGO_ANALISTA],
                "/cargos/1/editar/",
                "Editar cargo corporativo",
            ),
        )
        for operacao, cargos, rota, titulo in casos:
            with self.subTest(operacao=operacao):
                self.preparar(cargos=cargos)
                self.selecionar_perfil("gestor")

                # O ator altera os campos, mas seleciona Cancelar.
                self.abrir_pagina(rota, titulo)
                self.preencher_campos(
                    {"nome": "Cargo Cancelado", "descricao": "Não persistir"}
                )
                self.clicar("cancelar")

                # O sistema retorna à lista e mantém o estado inicial.
                self.assertEqual(
                    self.browser.find_element(By.TAG_NAME, "h1").text,
                    "Cargos corporativos",
                )
                self.assert_texto_ausente("Cargo Cancelado")
                if operacao == "edição":
                    self.assert_texto_presente("Analista")

    # 🟠 [A9] - PESQUISAR SEM CORRESPONDÊNCIA
    # ---------------------------------------------------------------

    def test_pesquisar_cargo_sem_correspondencia(self):
        self.preparar(cargos=[CARGO_ANALISTA])
        self.selecionar_perfil("financeiro")

        # O ator pesquisa por um cargo inexistente.
        self.abrir_pagina("/cargos/", "Cargos corporativos")
        self.pesquisar("Cargo Inexistente")

        # O sistema apresenta resultado vazio observável.
        self.assert_mensagem("Nenhum cargo encontrado.")
        self.assertEqual(
            len(self.browser.find_elements(By.CSS_SELECTOR, '[data-testid="cargo"]')),
            0,
        )

    # 🔴 [E1] - NOME OBRIGATÓRIO AUSENTE
    # ---------------------------------------------------------------

    def test_rejeitar_nome_ausente_no_cadastro_e_edicao(self):
        self._verificar_campo_obrigatorio("nome", "Nome é obrigatório.")

    # 🔴 [E2] - DESCRIÇÃO OBRIGATÓRIA AUSENTE
    # ---------------------------------------------------------------

    def test_rejeitar_descricao_ausente_no_cadastro_e_edicao(self):
        self._verificar_campo_obrigatorio(
            "descricao", "Descrição é obrigatória."
        )

    def _verificar_campo_obrigatorio(self, campo, mensagem):
        for operacao in ("cadastro", "edição"):
            with self.subTest(operacao=operacao, campo=campo):
                self.preparar(
                    cargos=[] if operacao == "cadastro" else [CARGO_ANALISTA]
                )
                self.selecionar_perfil("administrador")
                rota = "/cargos/novo/" if operacao == "cadastro" else "/cargos/1/editar/"
                titulo = "Cadastrar cargo corporativo" if operacao == "cadastro" else "Editar cargo corporativo"
                dados = {"nome": "Analista", "descricao": "Analisa as operações"}
                dados[campo] = ""

                # O ator omite o campo e tenta salvar. [RN1]
                self.abrir_pagina(rota, titulo)
                self.preencher_campos(dados)
                self.clicar("salvar")

                # O sistema rejeita a operação e permanece no formulário.
                self.assert_mensagem(mensagem)
                self.assertEqual(
                    self.browser.find_element(By.TAG_NAME, "h1").text,
                    titulo,
                )

    # 🔴 [E3] - NOME DUPLICADO
    # ---------------------------------------------------------------

    def test_rejeitar_nome_duplicado_no_cadastro_e_edicao(self):
        for operacao in ("cadastro", "edição"):
            with self.subTest(operacao=operacao):
                cargos = [CARGO_SUPERVISOR]
                if operacao == "edição":
                    cargos.append(CARGO_ANALISTA)
                self.preparar(cargos=cargos)
                self.selecionar_perfil("gestor")

                # O ator tenta cadastrar ou renomear outro registro para
                # Supervisor. [RN3]
                rota = "/cargos/novo/" if operacao == "cadastro" else "/cargos/1/editar/"
                titulo = "Cadastrar cargo corporativo" if operacao == "cadastro" else "Editar cargo corporativo"
                self.abrir_pagina(rota, titulo)
                self.preencher_campos(
                    {"nome": "Supervisor", "descricao": "Descrição válida"}
                )
                self.clicar("salvar")

                # O sistema rejeita a duplicidade e preserva os registros.
                self.assert_mensagem("Nome de cargo já cadastrado.")

    # 🟣 [RN1] - CAMPOS OBRIGATÓRIOS
    # ---------------------------------------------------------------
    # Nome e descrição são obrigatórios.

    # 🟣 [RN2] - STATUS INICIAL
    # ---------------------------------------------------------------
    # Todo cargo corporativo é cadastrado com status inicial Ativo.

    # 🟣 [RN3] - UNICIDADE DO NOME
    # ---------------------------------------------------------------
    # Nomes são únicos, desconsiderando o próprio registro na edição. A regra
    # não impede que diferentes cooperados possuam o mesmo cargo.

    # 🟣 [RN4] - ASSOCIAÇÕES E HISTÓRICO
    # ---------------------------------------------------------------
    # A consulta detalhada mostra todos os associados atuais e o histórico de
    # atribuições e desatribuições, não uma auditoria cadastral.

    # 🟣 [RN5] - PRESERVAÇÃO DOS VÍNCULOS
    # ---------------------------------------------------------------
    # Alterar o status do cargo não encerra vínculos existentes.

    # 🔵 [DR] - DADOS E RESULTADOS ESPERADOS
    # ---------------------------------------------------------------
    # O cadastro principal cria Analista de Operações ativo; cada teste prepara
    # seus próprios cargos, cooperados e vínculos nos arquivos temporários.
