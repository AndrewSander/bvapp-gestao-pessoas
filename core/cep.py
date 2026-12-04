"""Validação determinística do catálogo de CEPs do projeto acadêmico."""

import re


CEPS_VALIDOS = {"58000-000", "58322-000", "58280-000", "58700-000"}


class CepFormatoError(ValueError):
    """CEP fora do formato 00000-000."""


class CepNaoCatalogadoError(ValueError):
    """CEP formatado, mas ausente do catálogo local."""


def validar_cep(cep):
    valor = str(cep or "")
    if not re.fullmatch(r"\d{5}-\d{3}", valor):
        raise CepFormatoError(valor)
    if valor not in CEPS_VALIDOS:
        raise CepNaoCatalogadoError(valor)
    return valor
