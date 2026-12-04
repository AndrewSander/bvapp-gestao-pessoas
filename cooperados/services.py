"""Serviço de gestão de cooperados."""

from datetime import date

from core.cep import CepFormatoError, CepNaoCatalogadoError, validar_cep


class CooperadoError(Exception):
    """Erro de domínio relacionado a cooperados."""


class ValidacaoCooperadoError(CooperadoError):
    """Dados obrigatórios ou formatos inválidos."""


class DuplicidadeCooperadoError(CooperadoError):
    """CPF ou email já utilizado por outro cooperado."""


class CooperadoService:
    """Interface pública do serviço de gestão de cooperados."""

    def __init__(self, storage=None, vinculos_storage=None):
        self.storage = storage
        self.vinculos_storage = vinculos_storage

    def cadastrar(self, dados: dict) -> dict:
        registro = self._validar_novo(dados)
        registros = self.storage.read_all()
        registro["id"] = registro.get("id") or self._proximo_id(registros)
        registro.setdefault("status", "ativo")
        registro.setdefault("excluido", False)
        registros.append(registro)
        self.storage.write_all(registros)
        return registro

    def listar(self, *, incluir_excluidos: bool = False) -> list[dict]:
        registros = self.storage.read_all()
        if incluir_excluidos:
            return registros
        return [registro for registro in registros if not registro.get("excluido", False)]

    def pesquisar(self, termo: str) -> list[dict]:
        consulta = str(termo).casefold()
        return [
            registro
            for registro in self.listar()
            if consulta in str(registro.get("nome", "")).casefold()
            or consulta in str(registro.get("cpf", "")).casefold()
        ]

    def obter(self, cooperado_id: int | str) -> dict:
        for registro in self.storage.read_all():
            if str(registro.get("id")) == str(cooperado_id):
                return registro
        raise CooperadoError(f"Cooperado inexistente: {cooperado_id}")

    def atualizar(self, cooperado_id: int | str, dados: dict) -> dict:
        atual = self.obter(cooperado_id)
        atualizado = {**atual, **dados, "id": atual["id"]}
        for campo in self.CAMPOS_OBRIGATORIOS:
            if atualizado.get(campo) in (None, ""):
                raise ValidacaoCooperadoError(f"Campo obrigatório: {campo}")
        self._validar_data_e_cep(atualizado)
        registros = self.storage.read_all()
        self._verificar_unicidade(atualizado, registros, proprio_id=atual["id"])
        return self.storage.replace(atual["id"], atualizado)

    def alterar_status(self, cooperado_id: int | str, status: str) -> dict:
        if status not in {"ativo", "inativo"}:
            raise ValidacaoCooperadoError("Status inválido")
        return self.atualizar(cooperado_id, {"status": status})

    def excluir_logicamente(self, cooperado_id: int | str) -> dict:
        atual = self.obter(cooperado_id)
        return self.storage.replace(atual["id"], {"excluido": True})

    CAMPOS_OBRIGATORIOS = (
        "nome", "data_nascimento", "nacionalidade", "estado_civil", "cpf",
        "profissao", "logradouro", "numero", "bairro", "municipio", "estado",
        "cep", "cota", "telefone", "email", "data_ingresso", "status",
    )
    def _validar_novo(self, dados):
        for campo in self.CAMPOS_OBRIGATORIOS:
            if dados.get(campo) in (None, ""):
                raise ValidacaoCooperadoError(f"Campo obrigatório: {campo}")
        self._validar_data_e_cep(dados)
        registros = self.storage.read_all()
        self._verificar_unicidade(dados, registros)
        return dict(dados)

    @classmethod
    def _validar_data_e_cep(cls, dados):
        try:
            nascimento = date.fromisoformat(str(dados["data_nascimento"]))
        except (TypeError, ValueError) as exc:
            raise ValidacaoCooperadoError("Data de nascimento inválida") from exc
        if nascimento > date.today():
            raise ValidacaoCooperadoError("Data de nascimento futura")
        try:
            validar_cep(dados.get("cep"))
        except CepFormatoError as exc:
            raise ValidacaoCooperadoError("CEP inválido")
        except CepNaoCatalogadoError as exc:
            raise ValidacaoCooperadoError("CEP fora do catálogo local")

    @staticmethod
    def _verificar_unicidade(dados, registros, proprio_id=None):
        for registro in registros:
            if proprio_id is not None and registro.get("id") == proprio_id:
                continue
            if registro.get("cpf") == dados.get("cpf"):
                raise DuplicidadeCooperadoError("CPF já cadastrado")
            if registro.get("email") == dados.get("email"):
                raise DuplicidadeCooperadoError("Email já cadastrado")

    @staticmethod
    def _proximo_id(registros):
        return max((int(registro.get("id", 0)) for registro in registros), default=0) + 1
