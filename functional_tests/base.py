"""Infraestrutura compartilhada pelos futuros testes funcionais."""

import os
from pathlib import Path
from tempfile import TemporaryDirectory

from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from django.test import override_settings
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait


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

    @staticmethod
    def _headless_enabled():
        value = os.environ.get("BVAPP_HEADLESS", "1").strip().lower()
        return value not in {"0", "false", "no", "off"}

    def _cleanup_json_data(self):
        self._json_settings.disable()
        self._json_temp_dir.cleanup()
