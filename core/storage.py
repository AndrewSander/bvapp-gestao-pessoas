"""Contrato mínimo para armazenamento JSON.

As operações permanecem deliberadamente sem implementação nesta etapa RED.
"""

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
        raise NotImplementedError

    def write_all(self, records: list[dict]) -> None:
        raise NotImplementedError

    def replace(self, record_id: int | str, values: dict) -> dict:
        raise NotImplementedError
