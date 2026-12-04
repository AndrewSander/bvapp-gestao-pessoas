'''
UC002 - Atribuir cargos a cooperados

Objetivo: Permitir a atribuição e a substituição de cargos corporativos de cooperados.

Requisitos:
- RF02003

Atores:
- Administrador do sistema
- Gestor

Responsável pela elaboração: Andrew Sander Felix de Aragão Pinheiro
'''

from selenium.webdriver.common.by import By

from functional_tests.base import FunctionalTestCase
from functional_tests.fixtures import (
    ATRIBUICAO_ANALISTA_ATIVA,
    ATRIBUICAO_ANALISTA_INATIVA,
    ATRIBUICAO_SUPERVISOR_ATIVA,
    CARGO_ANALISTA,
    CARGO_SUPERVISOR,
    COOPERADO_ANA,
    preparar_dados,
)


class AtribuirCargosTest(FunctionalTestCase):
    def preparar(self, *, atribuicoes=None):
        preparar_dados(
            self.json_data_dir,
            cooperados=[COOPERADO_ANA],
            cargos=[CARGO_ANALISTA, CARGO_SUPERVISOR],
            atribuicoes=atribuicoes or [],
        )

    # 🟢 [FP] - FLUXO PRINCIPAL
    # ---------------------------------------------------------------

    def test_atribuir_cargo_existente_a_cooperado_sem_cargo_ativo(self):
        # Ana Martins está cadastrada e não possui cargo ativo. Os cargos
        # Analista e Supervisor existem. Cada perfil executa o fluxo com dados
        # preparados novamente, sem depender da execução de outro teste.
        for perfil in ("administrador", "gestor"):
            with self.subTest(perfil=perfil):
                self.preparar()
                self.selecionar_perfil(perfil)

                # O ator acessa a página "Atribuição de cargos" e pesquisa Ana.
                self.abrir_pagina("/atribuicoes/", "Atribuição de cargos")
                self.pesquisar("Ana Martins")
                self.assert_texto_presente("Ana Martins")

                # O ator seleciona "Atribuir cargo" e o sistema apresenta os
                # cargos corporativos existentes.
                self.clicar_acao("atribuir-cargo", 1)
                self.assertEqual(
                    self.browser.find_element(By.TAG_NAME, "h1").text,
                    "Atribuir cargo",
                )
                self.assert_texto_presente("Analista")
                self.assert_texto_presente("Supervisor")

                # O ator escolhe Analista e confirma a atribuição. [E1][E2]
                self.preencher_campos({"cargo": "1"})
                self.clicar("confirmar")
                self.assert_mensagem("Cargo atribuído com sucesso.")

                # O ator consulta os cargos de Ana e verifica um único vínculo
                # ativo com Analista. [A1]
                self.abrir_pagina("/atribuicoes/1/", "Cargos de Ana Martins")
                self.assertEqual(
                    len(
                        self.browser.find_elements(
                            By.CSS_SELECTOR,
                            '[data-testid="vinculo"][data-cargo-id="1"]'
                            '[data-ativo="true"]',
                        )
                    ),
                    1,
                )

    # 🟠 [A1] - CONSULTAR CARGOS ATRIBUÍDOS
    # ---------------------------------------------------------------

    def test_consultar_vinculos_conforme_estado_preparado(self):
        # A pré-condição contém Analista inativo e Supervisor ativo para Ana.
        self.preparar(
            atribuicoes=[
                ATRIBUICAO_ANALISTA_INATIVA,
                ATRIBUICAO_SUPERVISOR_ATIVA,
            ]
        )
        self.selecionar_perfil("administrador")

        # O ator consulta os cargos atribuídos à cooperada.
        self.abrir_pagina("/atribuicoes/1/", "Cargos de Ana Martins")

        # O sistema apresenta os vínculos exatamente conforme a preparação.
        self.assertEqual(
            len(
                self.browser.find_elements(
                    By.CSS_SELECTOR,
                    '[data-testid="vinculo"][data-cargo-id="1"]'
                    '[data-ativo="false"]',
                )
            ),
            1,
        )
        self.assertEqual(
            len(
                self.browser.find_elements(
                    By.CSS_SELECTOR,
                    '[data-testid="vinculo"][data-cargo-id="2"]'
                    '[data-ativo="true"]',
                )
            ),
            1,
        )

    # 🟠 [A2] - SUBSTITUIR CARGO ATIVO
    # ---------------------------------------------------------------

    def test_substituir_cargo_e_desativar_vinculo_anterior(self):
        # Ana possui somente Analista ativo antes de cada execução.
        for perfil in ("administrador", "gestor"):
            with self.subTest(perfil=perfil):
                self.preparar(atribuicoes=[ATRIBUICAO_ANALISTA_ATIVA])
                self.selecionar_perfil(perfil)

                # O ator acessa a substituição, seleciona Supervisor e confirma.
                self.abrir_pagina(
                    "/atribuicoes/1/substituir/", "Substituir cargo"
                )
                self.preencher_campos({"cargo": "2"})
                self.clicar("confirmar")
                self.assert_mensagem("Cargo substituído com sucesso.")

                # O sistema mantém um único vínculo ativo, agora com Supervisor.
                self.abrir_pagina("/atribuicoes/1/", "Cargos de Ana Martins")
                ativos = self.browser.find_elements(
                    By.CSS_SELECTOR,
                    '[data-testid="vinculo"][data-ativo="true"]',
                )
                self.assertEqual(len(ativos), 1)
                self.assertEqual(ativos[0].get_attribute("data-cargo-id"), "2")

                # O vínculo anterior com Analista fica inativo e registra a
                # data de desatribuição. [RN1]
                anterior = self.browser.find_element(
                    By.CSS_SELECTOR,
                    '[data-testid="vinculo"][data-cargo-id="1"]'
                    '[data-ativo="false"]',
                )
                self.assertNotEqual(
                    anterior.find_element(
                        By.CSS_SELECTOR, '[data-testid="data-desatribuicao"]'
                    ).text,
                    "",
                )

    # 🟠 [A3] - CONSULTAR HISTÓRICO DA SUBSTITUIÇÃO
    # ---------------------------------------------------------------

    def test_consultar_historico_de_atribuicoes_e_desatribuicoes(self):
        # Os vínculos são preparados independentemente: Analista foi encerrado
        # em 11/08/2025 e Supervisor está ativo.
        self.preparar(
            atribuicoes=[
                ATRIBUICAO_ANALISTA_INATIVA,
                ATRIBUICAO_SUPERVISOR_ATIVA,
            ]
        )
        self.selecionar_perfil("gestor")

        # O ator abre o histórico da cooperada.
        self.abrir_pagina("/atribuicoes/1/", "Cargos de Ana Martins")
        self.clicar("consultar-historico")
        self.assertEqual(
            self.browser.find_element(By.TAG_NAME, "h1").text,
            "Histórico de cargos de Ana Martins",
        )

        # O sistema apresenta o cargo anterior, sua data de desatribuição e o
        # cargo atual, sem depender da execução de [A2].
        self.assert_texto_presente("Analista")
        self.assert_texto_presente("11/08/2025")
        self.assert_texto_presente("Supervisor")
        self.assert_texto_presente("Ativo")

    # 🟠 [A4] - CANCELAR ATRIBUIÇÃO OU SUBSTITUIÇÃO
    # ---------------------------------------------------------------

    def test_cancelar_atribuicao_e_substituicao_sem_alterar_vinculos(self):
        casos = (
            ("atribuição", [], "/atribuicoes/1/novo/", "Atribuir cargo", "1"),
            (
                "substituição",
                [ATRIBUICAO_ANALISTA_ATIVA],
                "/atribuicoes/1/substituir/",
                "Substituir cargo",
                "2",
            ),
        )
        for operacao, atribuicoes, rota, titulo, cargo in casos:
            with self.subTest(operacao=operacao):
                self.preparar(atribuicoes=atribuicoes)
                self.selecionar_perfil("administrador")

                # O ator seleciona um cargo, mas cancela antes de confirmar.
                self.abrir_pagina(rota, titulo)
                self.preencher_campos({"cargo": cargo})
                self.clicar("cancelar")

                # O sistema retorna à consulta e preserva o estado inicial.
                self.assertEqual(
                    self.browser.find_element(By.TAG_NAME, "h1").text,
                    "Cargos de Ana Martins",
                )
                ativos = self.browser.find_elements(
                    By.CSS_SELECTOR,
                    '[data-testid="vinculo"][data-ativo="true"]',
                )
                self.assertEqual(len(ativos), len(atribuicoes))
                if atribuicoes:
                    self.assertEqual(
                        ativos[0].get_attribute("data-cargo-id"), "1"
                    )

    # 🔴 [E1] - CARGO JÁ ATIVO
    # ---------------------------------------------------------------

    def test_rejeitar_atribuicao_repetida_e_substituicao_pelo_mesmo_cargo(self):
        casos = (
            ("atribuição repetida", "/atribuicoes/1/novo/", "Atribuir cargo"),
            (
                "substituição pelo mesmo cargo",
                "/atribuicoes/1/substituir/",
                "Substituir cargo",
            ),
        )
        for operacao, rota, titulo in casos:
            with self.subTest(operacao=operacao):
                self.preparar(atribuicoes=[ATRIBUICAO_ANALISTA_ATIVA])
                self.selecionar_perfil("administrador")

                # O ator tenta confirmar Analista, que já está ativo. [RN2]
                self.abrir_pagina(rota, titulo)
                self.preencher_campos({"cargo": "1"})
                self.clicar("confirmar")

                # O sistema rejeita a operação e não duplica o vínculo ativo.
                self.assert_mensagem("Este cargo já está ativo para a cooperada.")
                self.abrir_pagina("/atribuicoes/1/", "Cargos de Ana Martins")
                self.assertEqual(
                    len(
                        self.browser.find_elements(
                            By.CSS_SELECTOR,
                            '[data-testid="vinculo"][data-cargo-id="1"]'
                            '[data-ativo="true"]',
                        )
                    ),
                    1,
                )

    # 🔴 [E2] - CARGO INEXISTENTE
    # ---------------------------------------------------------------

    def test_rejeitar_cargo_inexistente_na_atribuicao_e_substituicao(self):
        casos = (
            ("atribuição", [], "/atribuicoes/1/novo/", "Atribuir cargo"),
            (
                "substituição",
                [ATRIBUICAO_ANALISTA_ATIVA],
                "/atribuicoes/1/substituir/",
                "Substituir cargo",
            ),
        )
        for operacao, atribuicoes, rota, titulo in casos:
            with self.subTest(operacao=operacao):
                self.preparar(atribuicoes=atribuicoes)
                self.selecionar_perfil("gestor")

                # O ator pesquisa um cargo que não existe.
                self.abrir_pagina(rota, titulo)
                self.preencher_campos({"pesquisa_cargo": "Cargo Inexistente"})
                self.clicar("pesquisar-cargo")

                # O sistema informa a ausência e impede a confirmação. [RN3]
                self.assert_mensagem("Nenhum cargo encontrado.")
                self.assertFalse(
                    self.browser.find_element(By.ID, "confirmar").is_enabled()
                )

    def test_gestor_nao_recebe_permissao_de_manter_cooperados(self):
        # A permissão de atribuir cargos não concede ao Gestor a manutenção
        # cadastral prevista exclusivamente no RF02002.
        self.preparar()
        self.selecionar_perfil("gestor")
        self.abrir_pagina("/cooperados/novo/", "Acesso negado")
        self.assert_mensagem("Você não possui permissão para esta operação.")

    # 🟣 [RN1] - SUBSTITUIÇÃO DO VÍNCULO ATIVO
    # ---------------------------------------------------------------
    # Ao substituir o cargo, o vínculo anterior é inativado, recebe a data de
    # desatribuição e somente o novo vínculo permanece ativo.

    # 🟣 [RN2] - IMPEDIMENTO DE REPETIÇÃO
    # ---------------------------------------------------------------
    # O mesmo cargo já ativo não pode ser atribuído novamente nem escolhido
    # como seu próprio substituto.

    # 🟣 [RN3] - CARGO CORPORATIVO EXISTENTE
    # ---------------------------------------------------------------
    # A atribuição e a substituição exigem um cargo corporativo existente.

    # 🔵 [DR] - DADOS E RESULTADOS ESPERADOS
    # ---------------------------------------------------------------
    # Ana Martins inicia sem cargo no FP; Analista e Supervisor são cargos
    # existentes. Cada teste prepara explicitamente os vínculos necessários.
