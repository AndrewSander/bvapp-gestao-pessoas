"""Contrato inicial do serviço de atribuição de cargos (RF02003)."""


class AtribuicaoError(Exception):
    """Erro de domínio relacionado a vínculos de cargos."""


class ValidacaoAtribuicaoError(AtribuicaoError):
    """Dados insuficientes ou inválidos para uma atribuição."""


class CooperadoNaoEncontradoError(AtribuicaoError):
    """Cooperado informado não existe."""


class CargoNaoEncontradoError(AtribuicaoError):
    """Cargo informado não existe."""


class AtribuicaoDuplicadaError(AtribuicaoError):
    """O cargo já está ativo para o cooperado."""


class AtribuicaoService:
    def __init__(self, atribuicoes_storage=None, cooperados_storage=None, cargos_storage=None):
        self.atribuicoes_storage = atribuicoes_storage
        self.cooperados_storage = cooperados_storage
        self.cargos_storage = cargos_storage

    def atribuir(self, cooperado_id, cargo_id, data_atribuicao=None):
        raise NotImplementedError

    def listar_por_cooperado(self, cooperado_id):
        raise NotImplementedError

    def substituir(self, cooperado_id, cargo_id, data_atribuicao=None, data_desatribuicao=None):
        raise NotImplementedError

    def historico(self, cooperado_id):
        raise NotImplementedError
