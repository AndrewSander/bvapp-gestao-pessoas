"""Testes unitários do serviço de gestão de cooperados (RF02002)."""

import json
import tempfile
import unittest
from pathlib import Path

from core.storage import JsonStorage
from functional_tests.fixtures import (
    ATRIBUICAO_ANALISTA_ATIVA,
    COOPERADO_ANA,
    COOPERADO_BRUNO,
    copia,
)
from cooperados.services import (
    CooperadoError,
    CooperadoService,
    DuplicidadeCooperadoError,
    ValidacaoCooperadoError,
)


class CooperadoServiceTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory(prefix="bvapp-cooperados-unit-")
        self.directory = Path(self.temp_dir.name)
        self.storage = JsonStorage(self.directory, "cooperados.json")
        self.vinculos = JsonStorage(self.directory, "atribuicoes.json")
        self.service = CooperadoService(self.storage, self.vinculos)

    def tearDown(self):
        self.temp_dir.cleanup()

    def preparar(self, cooperados=None, atribuicoes=None):
        # Pré-condições independentes são escritas diretamente, sem usar o
        # comportamento ainda não implementado do armazenamento sob teste.
        self.storage.path.write_text(
            json.dumps(cooperados or [], ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        self.vinculos.path.write_text(
            json.dumps(atribuicoes or [], ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    def test_cadastra_cooperado_valido_com_opcionais(self):
        self.preparar()

        criado = self.service.cadastrar(dict(COOPERADO_ANA))

        self.assertEqual(criado["nome"], "Ana Martins")
        self.assertEqual(self.service.obter(criado["id"])["cpf"], COOPERADO_ANA["cpf"])

    def test_cadastra_sem_rg_orgao_ou_complemento(self):
        dados = copia(COOPERADO_ANA, rg=None, orgao_expedidor=None, complemento=None)
        self.preparar()

        criado = self.service.cadastrar(dados)

        self.assertIsNone(criado["rg"])
        self.assertIsNone(criado["orgao_expedidor"])
        self.assertIsNone(criado["complemento"])

    def test_rejeita_campos_obrigatorios_ausentes_sem_alterar_dados(self):
        self.preparar([COOPERADO_ANA])
        campos = ("nome", "cpf", "email", "logradouro", "numero", "bairro", "municipio", "estado", "cep")

        for campo in campos:
            with self.subTest(campo=campo):
                dados = copia(COOPERADO_BRUNO)
                dados[campo] = ""
                with self.assertRaises(ValidacaoCooperadoError):
                    self.service.cadastrar(dados)
                self.assertEqual(self.storage.read_all(), [COOPERADO_ANA])

    def test_rejeita_cpf_duplicado(self):
        self.preparar([COOPERADO_ANA])

        with self.assertRaises(DuplicidadeCooperadoError):
            self.service.cadastrar(copia(COOPERADO_BRUNO, cpf=COOPERADO_ANA["cpf"]))

        self.assertEqual(self.storage.read_all(), [COOPERADO_ANA])

    def test_rejeita_email_duplicado(self):
        self.preparar([COOPERADO_ANA])

        with self.assertRaises(DuplicidadeCooperadoError):
            self.service.cadastrar(copia(COOPERADO_BRUNO, email=COOPERADO_ANA["email"]))

        self.assertEqual(self.storage.read_all(), [COOPERADO_ANA])

    def test_rejeita_data_futura_e_ceps_invalidos(self):
        casos = (
            ("data_nascimento", "2090-01-01"),
            ("cep", "58000000"),
            ("cep", "99999-999"),
        )
        for campo, valor in casos:
            with self.subTest(campo=campo, valor=valor):
                self.preparar()
                dados = copia(COOPERADO_ANA, **{campo: valor})
                with self.assertRaises(ValidacaoCooperadoError):
                    self.service.cadastrar(dados)
                self.assertEqual(self.storage.read_all(), [])

    def test_consulta_pesquisa_e_atualizacao_valida(self):
        self.preparar([COOPERADO_ANA, COOPERADO_BRUNO])

        self.assertEqual(len(self.service.listar()), 2)
        self.assertEqual(self.service.pesquisar("Ana"), [COOPERADO_ANA])
        atualizado = self.service.atualizar(
            1,
            {"nome": "Ana Martins Atualizada", "cpf": COOPERADO_ANA["cpf"], "email": COOPERADO_ANA["email"]},
        )

        self.assertEqual(atualizado["nome"], "Ana Martins Atualizada")
        self.assertEqual(self.service.obter(1)["email"], COOPERADO_ANA["email"])

    def test_atualizacao_conflitante_rejeita_cpf_ou_email_e_preserva_registro(self):
        self.preparar([COOPERADO_ANA, COOPERADO_BRUNO])

        for campo in ("cpf", "email"):
            with self.subTest(campo=campo):
                valor = COOPERADO_ANA[campo]
                with self.assertRaises(DuplicidadeCooperadoError):
                    self.service.atualizar(2, {campo: valor})
                self.assertEqual(self.service.obter(2), COOPERADO_BRUNO)

    def test_inativa_e_reativa_sem_encerrar_vinculos(self):
        self.preparar([COOPERADO_ANA], [ATRIBUICAO_ANALISTA_ATIVA])

        self.service.alterar_status(1, "inativo")
        self.assertEqual(self.service.obter(1)["status"], "inativo")
        self.assertEqual(self.vinculos.read_all(), [ATRIBUICAO_ANALISTA_ATIVA])
        self.service.alterar_status(1, "ativo")
        self.assertEqual(self.service.obter(1)["status"], "ativo")
        self.assertEqual(self.vinculos.read_all(), [ATRIBUICAO_ANALISTA_ATIVA])

    def test_exclusao_logica_oculta_consulta_mas_preserva_registro_fisico(self):
        self.preparar([COOPERADO_ANA])

        self.service.excluir_logicamente(1)

        self.assertEqual(self.service.listar(), [])
        registro = self.storage.read_all()[0]
        self.assertTrue(registro["excluido"])
        self.assertEqual(registro["id"], 1)

    def test_obter_cooperado_inexistente_gera_erro_de_dominio(self):
        self.preparar()

        with self.assertRaises(CooperadoError):
            self.service.obter(999)
