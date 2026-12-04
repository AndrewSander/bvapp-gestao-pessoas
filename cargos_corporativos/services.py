"""Contrato mínimo do serviço de cargos corporativos para o ciclo TDD."""


class CargoError(Exception):
    """Erro de domínio relacionado a cargos corporativos."""


class ValidacaoCargoError(CargoError):
    """Campos obrigatórios ou status inválidos."""


class DuplicidadeCargoError(CargoError):
    """Nome de cargo já utilizado por outro registro."""


class CargoService:
    def __init__(self, storage=None, atribuicoes_storage=None, cooperados_storage=None):
        self.storage = storage
        self.atribuicoes_storage = atribuicoes_storage
        self.cooperados_storage = cooperados_storage

    def cadastrar(self, dados: dict) -> dict:
        raise NotImplementedError

    def listar(self) -> list[dict]:
        raise NotImplementedError

    def pesquisar(self, termo: str) -> list[dict]:
        raise NotImplementedError

    def obter(self, cargo_id: int | str) -> dict:
        raise NotImplementedError

    def atualizar(self, cargo_id: int | str, dados: dict) -> dict:
        raise NotImplementedError

    def alterar_status(self, cargo_id: int | str, status: str) -> dict:
        raise NotImplementedError

    def associados(self, cargo_id: int | str) -> list[dict]:
        raise NotImplementedError

    def historico(self, cargo_id: int | str) -> list[dict]:
        raise NotImplementedError
