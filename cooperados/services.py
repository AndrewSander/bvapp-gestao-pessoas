"""Contrato mínimo do serviço de cooperados para o ciclo TDD."""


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
        raise NotImplementedError

    def listar(self, *, incluir_excluidos: bool = False) -> list[dict]:
        raise NotImplementedError

    def pesquisar(self, termo: str) -> list[dict]:
        raise NotImplementedError

    def obter(self, cooperado_id: int | str) -> dict:
        raise NotImplementedError

    def atualizar(self, cooperado_id: int | str, dados: dict) -> dict:
        raise NotImplementedError

    def alterar_status(self, cooperado_id: int | str, status: str) -> dict:
        raise NotImplementedError

    def excluir_logicamente(self, cooperado_id: int | str) -> dict:
        raise NotImplementedError
