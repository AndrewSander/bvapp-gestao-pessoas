"""Testes unitários da atribuição de cargos (RF02003)."""

import json
import tempfile
import unittest
from pathlib import Path

from core.storage import JsonStorage
from functional_tests.fixtures import (
    ATRIBUICAO_ANALISTA_ATIVA,
    CARGO_ANALISTA,
    CARGO_SUPERVISOR,
    COOPERADO_ANA,
    COOPERADO_BRUNO,
    copia,
)
from cooperados.atribuicoes import (
    AtribuicaoDuplicadaError,
    AtribuicaoService,
    CargoNaoEncontradoError,
    CooperadoNaoEncontradoError,
)


class AtribuicaoServiceTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory(prefix="bvapp-atribuicoes-unit-")
        self.directory = Path(self.temp_dir.name)
        self.atribuicoes = JsonStorage(self.directory, "atribuicoes.json")
        self.cooperados = JsonStorage(self.directory, "cooperados.json")
        self.cargos = JsonStorage(self.directory, "cargos.json")
        self.service = AtribuicaoService(self.atribuicoes, self.cooperados, self.cargos)

    def tearDown(self):
        self.temp_dir.cleanup()

    def preparar(self, *, atribuicoes=None, cooperados=None, cargos=None):
        for storage, registros in (
            (self.atribuicoes, atribuicoes or []),
            (self.cooperados, cooperados or [COOPERADO_ANA, COOPERADO_BRUNO]),
            (self.cargos, cargos or [CARGO_ANALISTA, CARGO_SUPERVISOR]),
        ):
            storage.path.write_text(
                json.dumps(registros, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )

    def test_atribui_cargo_existente_e_registra_data(self):
        self.preparar()

        vinculo = self.service.atribuir(1, 1, data_atribuicao="2025-09-01")

        self.assertEqual(vinculo["cooperado_id"], 1)
        self.assertEqual(vinculo["cargo_id"], 1)
        self.assertTrue(vinculo["ativo"])
        self.assertEqual(vinculo["data_atribuicao"], "2025-09-01")
        self.assertIsNone(vinculo["data_desatribuicao"])

    def test_consulta_atribuicoes_e_cooperado_sem_vinculo(self):
        self.preparar(atribuicoes=[ATRIBUICAO_ANALISTA_ATIVA])

        self.assertEqual(len(self.service.listar_por_cooperado(1)), 1)
        self.assertEqual(self.service.listar_por_cooperado(2), [])
        self.assertEqual(self.service.historico(1), [ATRIBUICAO_ANALISTA_ATIVA])

    def test_substitui_cargo_preserva_historico_e_um_unico_ativo(self):
        self.preparar(atribuicoes=[ATRIBUICAO_ANALISTA_ATIVA])

        novo = self.service.substituir(
            1, 2, data_atribuicao="2025-09-02", data_desatribuicao="2025-09-02"
        )

        registros = self.service.historico(1)
        anteriores = [item for item in registros if item["cargo_id"] == 1]
        ativos = [item for item in registros if item["ativo"]]
        self.assertEqual(len(registros), 2)
        self.assertFalse(anteriores[0]["ativo"])
        self.assertEqual(anteriores[0]["data_desatribuicao"], "2025-09-02")
        self.assertTrue(novo["ativo"])
        self.assertEqual(len(ativos), 1)
        self.assertEqual(ativos[0]["cargo_id"], 2)

    def test_rejeita_repeticao_e_preserva_registros(self):
        self.preparar(atribuicoes=[ATRIBUICAO_ANALISTA_ATIVA])
        antes = self.atribuicoes.read_all()

        with self.subTest(operacao="atribuição repetida"):
            with self.assertRaises(AtribuicaoDuplicadaError):
                self.service.atribuir(1, 1, data_atribuicao="2025-09-03")
            self.assertEqual(self.atribuicoes.read_all(), antes)

    def test_rejeita_nova_atribuicao_com_outro_cargo_enquanto_ha_ativo(self):
        self.preparar(atribuicoes=[ATRIBUICAO_ANALISTA_ATIVA])
        antes = self.atribuicoes.read_all()

        with self.assertRaises(AtribuicaoDuplicadaError):
            self.service.atribuir(1, 2, data_atribuicao="2025-09-03")

        self.assertEqual(self.atribuicoes.read_all(), antes)
        with self.subTest(operacao="substituição pelo mesmo cargo"):
            with self.assertRaises(AtribuicaoDuplicadaError):
                self.service.substituir(1, 1, data_atribuicao="2025-09-03")
            self.assertEqual(self.atribuicoes.read_all(), antes)

    def test_rejeita_entidades_inexistentes_sem_alterar_registros(self):
        self.preparar()
        antes = self.atribuicoes.read_all()
        casos = (
            (CooperadoNaoEncontradoError, 999, 1),
            (CargoNaoEncontradoError, 1, 999),
        )
        for excecao, cooperado_id, cargo_id in casos:
            with self.subTest(excecao=excecao.__name__):
                with self.assertRaises(excecao):
                    self.service.atribuir(cooperado_id, cargo_id)
                self.assertEqual(self.atribuicoes.read_all(), antes)

    def test_permite_mesmo_cargo_para_cooperados_diferentes(self):
        self.preparar()

        ana = self.service.atribuir(1, 1, data_atribuicao="2025-09-01")
        bruno = self.service.atribuir(2, 1, data_atribuicao="2025-09-02")

        self.assertNotEqual(ana["id"], bruno["id"])
        self.assertEqual(len(self.atribuicoes.read_all()), 2)
