"""Infraestrutura compartilhada pelos futuros testes funcionais."""

import os
from pathlib import Path
from tempfile import TemporaryDirectory

from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from django.test import override_settings
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class FunctionalTestCase(StaticLiveServerTestCase):
    """Fornece servidor, navegador e dados JSON isolados para cada teste."""

    host = "localhost"
    window_size = (1280, 900)

    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        try:
            options = Options()
            if cls._headless_enabled():
                options.add_argument("--headless=new")

            width, height = cls.window_size
            options.add_argument(f"--window-size={width},{height}")

            # Sem Service explícito, o Selenium Manager localiza o driver.
            cls.browser = webdriver.Chrome(options=options)
            cls.browser.set_window_size(width, height)
            cls.wait = WebDriverWait(
                cls.browser,
                float(os.environ.get("BVAPP_SELENIUM_TIMEOUT", "10")),
            )
        except Exception:
            super().tearDownClass()
            raise

    @classmethod
    def tearDownClass(cls):
        try:
            browser = getattr(cls, "browser", None)
            if browser is not None:
                browser.quit()
        finally:
            super().tearDownClass()

    def setUp(self):
        super().setUp()

        self.browser.get(self.live_server_url)
        self.browser.delete_all_cookies()
        self.browser.execute_script(
            "window.localStorage.clear(); window.sessionStorage.clear();"
        )

        self._json_temp_dir = TemporaryDirectory(prefix="bvapp-json-test-")
        self.json_data_dir = Path(self._json_temp_dir.name)
        self._json_settings = override_settings(
            JSON_DATA_DIR=self.json_data_dir,
        )
        self._json_settings.enable()
        self.addCleanup(self._cleanup_json_data)

    @property
    def server_url(self):
        """Retorna a URL do servidor HTTP isolado criado pelo Django."""

        return self.live_server_url

    def selecionar_perfil(self, perfil):
        """Seleciona o perfil didático isolado no navegador atual."""

        self.browser.add_cookie(
            {
                "name": "bvapp_perfil",
                "value": perfil,
                "path": "/",
            }
        )

    def abrir_pagina(self, caminho, titulo):
        """Abre uma rota e valida imediatamente seu título principal."""

        self.browser.get(f"{self.server_url}{caminho}")
        self.wait.until(
            lambda navegador: navegador.execute_script(
                "return document.readyState"
            ) == "complete"
        )
        cabecalho = self.browser.find_element(By.TAG_NAME, "h1")
        self.assertEqual(cabecalho.text, titulo)

    def preencher_campos(self, valores):
        """Preenche campos pelo atributo name usando valores visíveis."""

        for nome, valor in valores.items():
            campo = self.browser.find_element(By.NAME, nome)
            if campo.tag_name.lower() == "select":
                Select(campo).select_by_value(str(valor))
            else:
                campo.clear()
                if valor is not None:
                    campo.send_keys(str(valor))

    def clicar(self, element_id):
        """Seleciona um controle estável pelo ID."""

        element = self.browser.find_element(By.ID, element_id)
        element.click()
        try:
            self.wait.until(EC.staleness_of(element))
        except Exception:
            pass
        self.wait.until(
            lambda navegador: navegador.execute_script(
                "return document.readyState"
            ) == "complete"
        )

    def pesquisar(self, termo):
        """Executa a pesquisa padrão das páginas de listagem."""

        self.preencher_campos({"pesquisa": termo})
        self.clicar("pesquisar")
        self.wait.until(
            lambda navegador: navegador.execute_script(
                "return document.readyState"
            ) == "complete"
        )

    def registro(self, registro_id):
        """Retorna uma linha de registro identificada de forma estável."""

        return self.browser.find_element(
            By.CSS_SELECTOR,
            f'[data-testid="registro"][data-id="{registro_id}"]',
        )

    def clicar_acao(self, acao, registro_id):
        """Seleciona uma ação associada a um registro da listagem."""

        self.browser.find_element(
            By.CSS_SELECTOR,
            f'[data-testid="{acao}"][data-id="{registro_id}"]',
        ).click()

    def assert_mensagem(self, texto):
        """Verifica uma mensagem observável da interface."""

        mensagem = self.browser.find_element(
            By.CSS_SELECTOR,
            '[data-testid="mensagem"]',
        )
        self.assertEqual(mensagem.text, texto)

    def assert_texto_presente(self, texto):
        self.assertIn(texto, self.browser.find_element(By.TAG_NAME, "body").text)

    def assert_texto_ausente(self, texto):
        self.assertNotIn(
            texto,
            self.browser.find_element(By.TAG_NAME, "body").text,
        )

    @staticmethod
    def _headless_enabled():
        value = os.environ.get("BVAPP_HEADLESS", "1").strip().lower()
        return value not in {"0", "false", "no", "off"}

    def _cleanup_json_data(self):
        self._json_settings.disable()
        self._json_temp_dir.cleanup()
