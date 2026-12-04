"""Serviço de gestão de usinas com persistência JSON."""

import re


class UsinaError(Exception):
    """Erro de domínio relacionado a usinas."""


class ValidacaoUsinaError(UsinaError):
    """Dados obrigatórios, CEP ou potência inválidos."""


class DuplicidadeNomeError(UsinaError):
    """Nome de usina já utilizado."""


class DuplicidadeEnderecoError(UsinaError):
    """Endereço de usina já utilizado."""


class UsinaService:
    def __init__(self, storage=None, rateios_storage=None, associacoes_storage=None):
        self.storage = storage
        self.rateios_storage = rateios_storage
        self.associacoes_storage = associacoes_storage

    def cadastrar(self, dados):
        self._validar(dados)
        registros = self.storage.read_all()
        self._verificar_unicidade(dados, registros)
        registro = dict(dados)
        registro["id"] = registro.get("id") or self._proximo_id(registros)
        registros.append(registro)
        self.storage.write_all(registros)
        return registro

    def listar(self):
        return self.storage.read_all()

    def pesquisar(self, termo):
        consulta = str(termo).casefold()
        return [item for item in self.listar() if consulta in str(item.get("nome", "")).casefold()]

    def obter(self, usina_id):
        for item in self.listar():
            if str(item.get("id")) == str(usina_id):
                return item
        raise UsinaError(f"Usina inexistente: {usina_id}")

    def atualizar(self, usina_id, dados):
        atual = self.obter(usina_id)
        atualizado = {**atual, **dados, "id": atual["id"]}
        self._validar(atualizado)
        registros = self.listar()
        self._verificar_unicidade(atualizado, registros, proprio_id=atual["id"])
        return self.storage.replace(atual["id"], atualizado)

    def alterar_status(self, usina_id, status):
        if status not in {"ativo", "inativo"}:
            raise ValidacaoUsinaError("Status inválido")
        return self.atualizar(usina_id, {"status": status})

    def rateios_associados(self, usina_id):
        return [
            item for item in self.rateios_storage.read_all()
            if str(item.get("usina_id")) == str(usina_id)
        ]

    def associacoes_associadas(self, usina_id):
        return [
            item for item in self.associacoes_storage.read_all()
            if str(item.get("usina_id")) == str(usina_id)
        ]

    @classmethod
    def _validar(cls, dados):
        obrigatorios = (
            "nome", "logradouro", "numero", "bairro", "municipio",
            "estado", "cep", "potencia_instalada", "status",
        )
        for campo in obrigatorios:
            if dados.get(campo) in (None, ""):
                raise ValidacaoUsinaError(f"O campo {campo} é obrigatório")
        cep = str(dados["cep"])
        if not re.fullmatch(r"\d{5}-\d{3}", cep):
            raise ValidacaoUsinaError("Informe o CEP no formato 00000-000")
        if cep not in {"58000-000", "58322-000", "58280-000", "58700-000"}:
            raise ValidacaoUsinaError("CEP não encontrado no catálogo local")
        try:
            potencia = float(dados["potencia_instalada"])
        except (TypeError, ValueError) as erro:
            raise ValidacaoUsinaError("A potência instalada deve ser maior que zero") from erro
        if potencia <= 0:
            raise ValidacaoUsinaError("A potência instalada deve ser maior que zero")
        if dados["status"] not in {"ativo", "inativo"}:
            raise ValidacaoUsinaError("Status inválido")

    @classmethod
    def _verificar_unicidade(cls, dados, registros, proprio_id=None):
        outros = [item for item in registros if str(item.get("id")) != str(proprio_id)]
        if any(item.get("nome") == dados.get("nome") for item in outros):
            raise DuplicidadeNomeError("Já existe uma usina com este nome")
        campos = ("logradouro", "numero", "complemento", "bairro", "municipio", "estado", "cep")
        endereco = tuple(dados.get(campo) for campo in campos)
        if any(tuple(item.get(campo) for campo in campos) == endereco for item in outros):
            raise DuplicidadeEnderecoError("Já existe uma usina neste endereço")

    @staticmethod
    def _proximo_id(registros):
        return max((int(item.get("id", 0)) for item in registros), default=0) + 1
