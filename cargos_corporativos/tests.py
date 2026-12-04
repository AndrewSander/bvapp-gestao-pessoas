"""Testes unitários do serviço de cargos corporativos (RF02018)."""

import json
import tempfile
import unittest
from pathlib import Path

from core.storage import JsonStorage
from functional_tests.fixtures import (
    ATRIBUICAO_BRUNO_INATIVA,
    ATRIBUICAO_BRUNO_SUPERVISOR,
    ATRIBUICAO_SUPERVISOR_ATIVA,
    CARGO_ANALISTA,
    CARGO_ASSISTENTE,
    CARGO_SUPERVISOR,
    COOPERADO_ANA,
    COOPERADO_BRUNO,
)
from .services import CargoError, CargoService, DuplicidadeCargoError, ValidacaoCargoError


class CargoServiceTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory(prefix="bvapp-cargos-unit-")
        self.directory = Path(self.temp_dir.name)
        self.storage = JsonStorage(self.directory, "cargos.json")
        self.atribuicoes = JsonStorage(self.directory, "atribuicoes.json")
        self.cooperados = JsonStorage(self.directory, "cooperados.json")
        self.service = CargoService(self.storage, self.atribuicoes, self.cooperados)

    def tearDown(self):
        self.temp_dir.cleanup()

    def preparar(self, cargos=None, atribuicoes=None, cooperados=None):
        for storage, registros in (
            (self.storage, cargos or []),
            (self.atribuicoes, atribuicoes or []),
            (self.cooperados, cooperados or []),
        ):
            storage.path.write_text(
                json.dumps(registros, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )

    def test_cadastra_cargo_com_status_ativo_por_padrao(self):
        self.preparar()
        cargo = self.service.cadastrar({"nome": "Analista de Operações", "descricao": "Analisa as operações"})
        self.assertEqual(cargo["status"], "ativo")
        self.assertEqual(self.service.obter(cargo["id"])["nome"], "Analista de Operações")

    def test_rejeita_nome_e_descricao_obrigatorios_sem_alterar_dados(self):
        self.preparar([CARGO_ANALISTA])
        for campo in ("nome", "descricao"):
            with self.subTest(campo=campo):
                dados = {"nome": "Analista", "descricao": "Descrição"}
                dados[campo] = ""
                with self.assertRaises(ValidacaoCargoError):
                    self.service.cadastrar(dados)
                self.assertEqual(self.storage.read_all(), [CARGO_ANALISTA])

    def test_rejeita_nome_duplicado(self):
        self.preparar([CARGO_SUPERVISOR])
        with self.assertRaises(DuplicidadeCargoError):
            self.service.cadastrar({"nome": "Supervisor", "descricao": "Outro"})
        self.assertEqual(self.storage.read_all(), [CARGO_SUPERVISOR])

    def test_lista_pesquisa_e_consulta_detalhada(self):
        self.preparar([CARGO_ANALISTA, CARGO_SUPERVISOR])
        self.assertEqual(self.service.listar(), [CARGO_ANALISTA, CARGO_SUPERVISOR])
        self.assertEqual(self.service.pesquisar("analista"), [CARGO_ANALISTA])
        self.assertEqual(self.service.obter(2), CARGO_SUPERVISOR)

    def test_atualiza_nome_descricao_e_preserva_o_proprio_nome(self):
        self.preparar([CARGO_ANALISTA])
        atualizado = self.service.atualizar(1, {"nome": "Analista de Operações", "descricao": "Acompanha operações"})
        self.assertEqual(atualizado["nome"], "Analista de Operações")
        self.assertEqual(atualizado["descricao"], "Acompanha operações")

    def test_rejeita_atualizacao_para_nome_de_outro_cargo(self):
        self.preparar([CARGO_ANALISTA, CARGO_SUPERVISOR])
        with self.assertRaises(DuplicidadeCargoError):
            self.service.atualizar(1, {"nome": "Supervisor"})
        self.assertEqual(self.service.obter(1), CARGO_ANALISTA)

    def test_altera_status_sem_encerrar_vinculos(self):
        self.preparar([CARGO_SUPERVISOR], [ATRIBUICAO_SUPERVISOR_ATIVA])
        self.service.alterar_status(2, "inativo")
        self.assertEqual(self.service.obter(2)["status"], "inativo")
        self.assertEqual(self.atribuicoes.read_all(), [ATRIBUICAO_SUPERVISOR_ATIVA])
        self.service.alterar_status(2, "ativo")
        self.assertEqual(self.service.obter(2)["status"], "ativo")
        self.assertEqual(self.atribuicoes.read_all(), [ATRIBUICAO_SUPERVISOR_ATIVA])

    def test_consulta_multiplos_associados_ao_mesmo_cargo(self):
        self.preparar(
            [CARGO_SUPERVISOR],
            [ATRIBUICAO_SUPERVISOR_ATIVA, ATRIBUICAO_BRUNO_SUPERVISOR],
            [COOPERADO_ANA, COOPERADO_BRUNO],
        )
        associados = self.service.associados(2)
        self.assertEqual({item["nome"] for item in associados}, {"Ana Martins", "Bruno Lima"})

    def test_consulta_historico_de_atribuicoes_e_desatribuicoes(self):
        self.preparar(
            [CARGO_SUPERVISOR],
            [ATRIBUICAO_BRUNO_INATIVA, ATRIBUICAO_SUPERVISOR_ATIVA],
            [COOPERADO_ANA, COOPERADO_BRUNO],
        )
        historico = self.service.historico(2)
        self.assertEqual(len(historico), 2)
        self.assertEqual({item["nome"] for item in historico}, {"Ana Martins", "Bruno Lima"})
        self.assertIn("data_desatribuicao", historico[0])

    def test_cargo_sem_associacao_ou_historico_retorna_listas_vazias(self):
        self.preparar([CARGO_ASSISTENTE])
        self.assertEqual(self.service.associados(3), [])
        self.assertEqual(self.service.historico(3), [])

    def test_consulta_cargo_inexistente_gera_erro(self):
        self.preparar()
        with self.assertRaises(CargoError):
            self.service.obter(999)
