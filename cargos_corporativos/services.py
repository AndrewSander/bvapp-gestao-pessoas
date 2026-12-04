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
        return self.storage.read_all()

    def pesquisar(self, termo: str) -> list[dict]:
        consulta = str(termo).casefold()
        return [
            registro for registro in self.listar()
            if consulta in str(registro.get("nome", "")).casefold()
        ]

    def obter(self, cargo_id: int | str) -> dict:
        for registro in self.storage.read_all():
            if str(registro.get("id")) == str(cargo_id):
                return registro
        raise CargoError(f"Cargo inexistente: {cargo_id}")

    def atualizar(self, cargo_id: int | str, dados: dict) -> dict:
        atual = self.obter(cargo_id)
        atualizado = {**atual, **dados, "id": atual["id"]}
        self._validar_dados(atualizado)
        registros = self.storage.read_all()
        self._verificar_nome(atualizado["nome"], registros, proprio_id=atual["id"])
        return self.storage.replace(atual["id"], atualizado)

    def alterar_status(self, cargo_id: int | str, status: str) -> dict:
        if status not in {"ativo", "inativo"}:
            raise ValidacaoCargoError("Status inválido")
        return self.atualizar(cargo_id, {"status": status})

    def associados(self, cargo_id: int | str) -> list[dict]:
        atribuicoes = self.atribuicoes_storage.read_all()
        cooperados = {
            item["id"]: item
            for item in self.cooperados_storage.read_all()
        }
        resultado = []
        for vinculo in atribuicoes:
            if str(vinculo.get("cargo_id")) != str(cargo_id) or not vinculo.get("ativo"):
                continue
            cooperado = cooperados.get(vinculo.get("cooperado_id"), {})
            resultado.append({**vinculo, "nome": cooperado.get("nome", "")})
        return resultado

    def historico(self, cargo_id: int | str) -> list[dict]:
        atribuicoes = self.atribuicoes_storage.read_all()
        cooperados = {
            item["id"]: item
            for item in self.cooperados_storage.read_all()
        }
        resultado = []
        for vinculo in atribuicoes:
            if str(vinculo.get("cargo_id")) != str(cargo_id):
                continue
            cooperado = cooperados.get(vinculo.get("cooperado_id"), {})
            item = {**vinculo, "nome": cooperado.get("nome", "")}
            for campo in ("data_atribuicao", "data_desatribuicao"):
                valor = item.get(campo)
                item[f"{campo}_display"] = (
                    f"{valor[8:10]}/{valor[5:7]}/{valor[:4]}" if valor else ""
                )
            resultado.append(item)
        return resultado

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
