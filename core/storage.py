"""Contrato mínimo para armazenamento JSON.

As operações permanecem deliberadamente sem implementação nesta etapa RED.
"""

import json
from pathlib import Path


class JsonStorage:
    """Armazenamento de uma coleção JSON em um diretório configurável."""

    def __init__(self, directory: str | Path, filename: str):
        self.directory = Path(directory)
        self.filename = filename

    @property
    def path(self) -> Path:
        return self.directory / self.filename

    def read_all(self) -> list[dict]:
        if not self.path.exists():
            return []
        with self.path.open("r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
        return dados

    def write_all(self, records: list[dict]) -> None:
        self.directory.mkdir(parents=True, exist_ok=True)
        with self.path.open("w", encoding="utf-8", newline="\n") as arquivo:
            json.dump(records, arquivo, ensure_ascii=False, indent=2)
            arquivo.write("\n")

    def replace(self, record_id: int | str, values: dict) -> dict:
        records = self.read_all()
        for indice, record in enumerate(records):
            if str(record.get("id")) == str(record_id):
                atualizado = {**record, **values, "id": record["id"]}
                records[indice] = atualizado
                self.write_all(records)
                return atualizado
        raise KeyError(record_id)
