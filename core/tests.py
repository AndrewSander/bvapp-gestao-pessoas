"""Testes unitários do contrato de armazenamento JSON."""

import json
import tempfile
import unittest
from pathlib import Path

from django.conf import settings
from django.test import override_settings

from core.storage import JsonStorage


class JsonStorageTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory(prefix="bvapp-json-unit-")
        self.directory = Path(self.temp_dir.name)
        self.storage = JsonStorage(self.directory, "cooperados.json")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_le_como_lista_um_arquivo_json_existente(self):
        self.storage.path.write_text(
            '[{"id": 1, "nome": "Ana Martins"}]\n',
            encoding="utf-8",
        )

        self.assertEqual(self.storage.read_all(), [{"id": 1, "nome": "Ana Martins"}])

    def test_escreve_e_recupera_registros(self):
        registros = [{"id": 1, "nome": "Ana Martins"}]

        self.storage.write_all(registros)

        self.assertEqual(self.storage.read_all(), registros)

    def test_arquivo_inexistente_retorna_lista_vazia(self):
        self.assertEqual(self.storage.read_all(), [])

    def test_preserva_acentos_sem_mojibake(self):
        registros = [{"id": 1, "nome": "João da Silva", "cidade": "São Luís"}]

        self.storage.write_all(registros)

        conteudo = self.storage.path.read_text(encoding="utf-8")
        self.assertIn("João", conteudo)
        self.assertNotIn("\\u00e3", conteudo)
        self.assertEqual(self.storage.read_all(), registros)

    def test_substitui_um_registro_sem_perder_os_demais(self):
        registros = [
            {"id": 1, "nome": "Ana Martins"},
            {"id": 2, "nome": "Bruno Lima"},
        ]
        self.storage.write_all(registros)

        self.storage.replace(2, {"nome": "Bruno Lima Atualizado"})

        self.assertEqual(
            self.storage.read_all(),
            [
                {"id": 1, "nome": "Ana Martins"},
                {"id": 2, "nome": "Bruno Lima Atualizado"},
            ],
        )

    def test_respeita_o_diretorio_configurado(self):
        outro = Path(self.temp_dir.name) / "dados-configurados"
        with override_settings(JSON_DATA_DIR=outro):
            storage = JsonStorage(settings.JSON_DATA_DIR, "cooperados.json")
            storage.write_all([{"id": 7, "nome": "Cooperado Configurado"}])

        self.assertTrue((outro / "cooperados.json").exists())
        self.assertFalse(self.storage.path.exists())

    def test_grava_utf8_com_ensure_ascii_desativado(self):
        self.storage.write_all([{"id": 1, "nome": "Coração"}])

        documento = json.loads(self.storage.path.read_text(encoding="utf-8"))
        self.assertEqual(documento[0]["nome"], "Coração")

    def test_substitui_registro_com_id_textual_equivalente(self):
        self.storage.write_all([{"id": 1, "nome": "Ana Martins"}])

        atualizado = self.storage.replace("1", {"nome": "Ana Atualizada"})

        self.assertEqual(atualizado["id"], 1)
        self.assertEqual(self.storage.read_all()[0]["nome"], "Ana Atualizada")
