"""Testes unitários do serviço de gestão de usinas (RF02015)."""

import json
import tempfile
import unittest
from pathlib import Path

from core.storage import JsonStorage
from functional_tests.fixtures import (
    ASSOCIACAO_A1,
    RATEIO_R1,
    RATEIO_R2,
    USINA_AURORA,
    USINA_HORIZONTE,
    copia,
)
from usinas.services import (
    DuplicidadeEnderecoError,
    DuplicidadeNomeError,
    UsinaService,
    ValidacaoUsinaError,
)


class UsinaServiceTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory(prefix="bvapp-usinas-unit-")
        self.directory = Path(self.temp_dir.name)
        self.storage = JsonStorage(self.directory, "usinas.json")
        self.rateios = JsonStorage(self.directory, "rateios.json")
        self.associacoes = JsonStorage(self.directory, "associacoes.json")
        self.service = UsinaService(self.storage, self.rateios, self.associacoes)

    def tearDown(self):
        self.temp_dir.cleanup()

    def preparar(self, usinas=None, rateios=None, associacoes=None):
        for storage, registros in (
            (self.storage, usinas or []),
            (self.rateios, rateios or []),
            (self.associacoes, associacoes or []),
        ):
            storage.path.write_text(
                json.dumps(registros, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )

    def test_cadastra_usina_valida_com_opcionais(self):
        self.preparar()
        criada = self.service.cadastrar(dict(USINA_AURORA))
        self.assertEqual(criada["nome"], "Usina Aurora")
        self.assertEqual(self.service.obter(criada["id"])["cep"], "58322-000")

    def test_cadastra_sem_campos_opcionais(self):
        dados = copia(USINA_AURORA, complemento=None, descricao=None, data_instalacao=None)
        self.preparar()
        criada = self.service.cadastrar(dados)
        self.assertIsNone(criada["complemento"])
        self.assertIsNone(criada["descricao"])

    def test_rejeita_campos_obrigatorios_potencia_e_cep(self):
        self.preparar()
        obrigatorios = ("nome", "logradouro", "numero", "bairro", "municipio", "estado", "cep", "potencia_instalada", "status")
        for campo in obrigatorios:
            with self.subTest(campo=campo):
                dados = copia(USINA_AURORA, **{campo: ""})
                with self.assertRaises(ValidacaoUsinaError):
                    self.service.cadastrar(dados)
                self.assertEqual(self.storage.read_all(), [])
        for cep in ("58322000", "99999-999"):
            with self.subTest(cep=cep):
                with self.assertRaises(ValidacaoUsinaError):
                    self.service.cadastrar(copia(USINA_AURORA, cep=cep))
        for potencia in (0, -1):
            with self.subTest(potencia=potencia):
                with self.assertRaises(ValidacaoUsinaError):
                    self.service.cadastrar(copia(USINA_AURORA, potencia_instalada=potencia))

    def test_rejeita_nome_e_endereco_duplicados(self):
        self.preparar(usinas=[USINA_AURORA])
        with self.assertRaises(DuplicidadeNomeError):
            self.service.cadastrar(copia(USINA_HORIZONTE, nome="Usina Aurora"))
        with self.assertRaises(DuplicidadeEnderecoError):
            self.service.cadastrar(copia(USINA_HORIZONTE, nome="Outra usina", logradouro=USINA_AURORA["logradouro"], numero=USINA_AURORA["numero"], complemento=USINA_AURORA["complemento"], bairro=USINA_AURORA["bairro"], municipio=USINA_AURORA["municipio"], estado=USINA_AURORA["estado"], cep=USINA_AURORA["cep"]))
        self.assertEqual(self.storage.read_all(), [USINA_AURORA])

    def test_lista_pesquisa_consulta_e_rateios(self):
        self.preparar(usinas=[USINA_AURORA, USINA_HORIZONTE], rateios=[RATEIO_R1, RATEIO_R2], associacoes=[ASSOCIACAO_A1])
        self.assertEqual(len(self.service.listar()), 2)
        self.assertEqual([item["id"] for item in self.service.pesquisar("Aurora")], [1])
        self.assertEqual(self.service.obter(1)["nome"], "Usina Aurora")
        self.assertEqual(len(self.service.rateios_associados(1)), 2)
        self.assertEqual(self.service.rateios_associados(2), [])
        self.assertEqual(self.service.associacoes_associadas(1), [ASSOCIACAO_A1])

    def test_atualiza_sem_conflito_com_proprio_nome_e_endereco(self):
        self.preparar(usinas=[USINA_AURORA])
        atualizada = self.service.atualizar(1, {"potencia_instalada": 82, "descricao": "Atualizada"})
        self.assertEqual(atualizada["nome"], "Usina Aurora")
        self.assertEqual(self.service.obter(1)["potencia_instalada"], 82)

    def test_rejeita_atualizacao_conflitante_e_preserva_dados(self):
        self.preparar(usinas=[USINA_AURORA, USINA_HORIZONTE])
        antes = self.storage.read_all()
        with self.assertRaises(DuplicidadeNomeError):
            self.service.atualizar(2, {"nome": "Usina Aurora"})
        with self.assertRaises(DuplicidadeEnderecoError):
            self.service.atualizar(2, {"logradouro": USINA_AURORA["logradouro"], "numero": USINA_AURORA["numero"], "complemento": USINA_AURORA["complemento"], "bairro": USINA_AURORA["bairro"], "municipio": USINA_AURORA["municipio"], "estado": USINA_AURORA["estado"], "cep": USINA_AURORA["cep"]})
        self.assertEqual(self.storage.read_all(), antes)

    def test_altera_status_preservando_rateios_e_associacoes(self):
        self.preparar(usinas=[USINA_AURORA], rateios=[RATEIO_R1], associacoes=[ASSOCIACAO_A1])
        self.service.alterar_status(1, "inativo")
        self.service.alterar_status(1, "ativo")
        self.assertEqual(self.rateios.read_all(), [RATEIO_R1])
        self.assertEqual(self.associacoes.read_all(), [ASSOCIACAO_A1])
