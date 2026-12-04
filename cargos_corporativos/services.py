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
        self._validar_dados(dados)
        registros = self.storage.read_all()
        self._verificar_nome(dados["nome"], registros)
        registro = dict(dados)
        registro["id"] = registro.get("id") or self._proximo_id(registros)
        registro.setdefault("status", "ativo")
        registros.append(registro)
        self.storage.write_all(registros)
        return registro

    def listar(self) -> list[dict]:
        raise NotImplementedError

    def pesquisar(self, termo: str) -> list[dict]:
        raise NotImplementedError

    def obter(self, cargo_id: int | str) -> dict:
        for registro in self.storage.read_all():
            if str(registro.get("id")) == str(cargo_id):
                return registro
        raise CargoError(f"Cargo inexistente: {cargo_id}")

    def atualizar(self, cargo_id: int | str, dados: dict) -> dict:
        raise NotImplementedError

    def alterar_status(self, cargo_id: int | str, status: str) -> dict:
        raise NotImplementedError

    def associados(self, cargo_id: int | str) -> list[dict]:
        raise NotImplementedError

    def historico(self, cargo_id: int | str) -> list[dict]:
        raise NotImplementedError

    @staticmethod
    def _validar_dados(dados):
        if not dados.get("nome"):
            raise ValidacaoCargoError("Nome é obrigatório")
        if not dados.get("descricao"):
            raise ValidacaoCargoError("Descrição é obrigatória")

    @staticmethod
    def _verificar_nome(nome, registros, proprio_id=None):
        if any(
            registro.get("nome") == nome
            and (proprio_id is None or str(registro.get("id")) != str(proprio_id))
            for registro in registros
        ):
            raise DuplicidadeCargoError("Nome de cargo já cadastrado")

    @staticmethod
    def _proximo_id(registros):
        return max((int(registro.get("id", 0)) for registro in registros), default=0) + 1
