"""Contrato inicial do serviço de usinas para o ciclo TDD RED."""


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
        raise NotImplementedError

    def listar(self):
        raise NotImplementedError

    def pesquisar(self, termo):
        raise NotImplementedError

    def obter(self, usina_id):
        raise NotImplementedError

    def atualizar(self, usina_id, dados):
        raise NotImplementedError

    def alterar_status(self, usina_id, status):
        raise NotImplementedError

    def rateios_associados(self, usina_id):
        raise NotImplementedError

    def associacoes_associadas(self, usina_id):
        raise NotImplementedError
