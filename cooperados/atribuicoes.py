"""Serviço de atribuição de cargos corporativos a cooperados."""

from datetime import date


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
        self._validar_entidades(cooperado_id, cargo_id)
        registros = self.atribuicoes_storage.read_all()
        if any(
            self._mesmo(vinculo.get("cooperado_id"), cooperado_id)
            and self._mesmo(vinculo.get("cargo_id"), cargo_id)
            and vinculo.get("ativo")
            for vinculo in registros
        ):
            raise AtribuicaoDuplicadaError("Cargo já está ativo para o cooperado")
        vinculo = {
            "id": self._proximo_id(registros),
            "cooperado_id": cooperado_id,
            "cargo_id": cargo_id,
            "ativo": True,
            "data_atribuicao": data_atribuicao or date.today().isoformat(),
            "data_desatribuicao": None,
        }
        registros.append(vinculo)
        self.atribuicoes_storage.write_all(registros)
        return vinculo

    def listar_por_cooperado(self, cooperado_id):
        return [
            vinculo for vinculo in self.atribuicoes_storage.read_all()
            if self._mesmo(vinculo.get("cooperado_id"), cooperado_id)
        ]

    def substituir(self, cooperado_id, cargo_id, data_atribuicao=None, data_desatribuicao=None):
        self._validar_entidades(cooperado_id, cargo_id)
        registros = self.atribuicoes_storage.read_all()
        if any(
            self._mesmo(vinculo.get("cooperado_id"), cooperado_id)
            and self._mesmo(vinculo.get("cargo_id"), cargo_id)
            and vinculo.get("ativo")
            for vinculo in registros
        ):
            raise AtribuicaoDuplicadaError("Cargo já está ativo para o cooperado")
        hoje = data_desatribuicao or date.today().isoformat()
        atualizados = []
        for vinculo in registros:
            if self._mesmo(vinculo.get("cooperado_id"), cooperado_id) and vinculo.get("ativo"):
                atualizados.append({**vinculo, "ativo": False, "data_desatribuicao": hoje})
            else:
                atualizados.append(vinculo)
        novo = {
            "id": self._proximo_id(atualizados),
            "cooperado_id": cooperado_id,
            "cargo_id": cargo_id,
            "ativo": True,
            "data_atribuicao": data_atribuicao or hoje,
            "data_desatribuicao": None,
        }
        atualizados.append(novo)
        self.atribuicoes_storage.write_all(atualizados)
        return novo

    def historico(self, cooperado_id):
        return self.listar_por_cooperado(cooperado_id)

    def _validar_entidades(self, cooperado_id, cargo_id):
        if not self._existe(self.cooperados_storage, cooperado_id):
            raise CooperadoNaoEncontradoError(f"Cooperado inexistente: {cooperado_id}")
        if not self._existe(self.cargos_storage, cargo_id):
            raise CargoNaoEncontradoError(f"Cargo inexistente: {cargo_id}")

    @staticmethod
    def _existe(storage, record_id):
        return any(str(item.get("id")) == str(record_id) for item in storage.read_all())

    @staticmethod
    def _mesmo(primeiro, segundo):
        return str(primeiro) == str(segundo)

    @staticmethod
    def _proximo_id(registros):
        numeros = []
        for registro in registros:
            valor = str(registro.get("id", ""))
            if valor.startswith("V") and valor[1:].isdigit():
                numeros.append(int(valor[1:]))
        return f"V{max(numeros, default=0) + 1}"
