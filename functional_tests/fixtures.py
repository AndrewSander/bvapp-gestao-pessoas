"""Dados sintéticos e escrita direta das pré-condições funcionais."""

import json
from copy import deepcopy


ARQUIVOS_JSON = {
    "cooperados": "cooperados.json",
    "cargos": "cargos.json",
    "atribuicoes": "atribuicoes.json",
    "usinas": "usinas.json",
    "rateios": "rateios.json",
    "associacoes": "associacoes.json",
}

COOPERADO_ANA = {
    "id": 1,
    "nome": "Ana Martins",
    "data_nascimento": "1990-04-15",
    "nacionalidade": "brasileira",
    "estado_civil": "solteira",
    "cpf": "529.982.247-25",
    "rg": "1234567",
    "orgao_expedidor": "SSP/PB",
    "profissao": "engenheira",
    "logradouro": "Rua das Flores",
    "numero": "100",
    "complemento": "Apartamento 201",
    "bairro": "Centro",
    "municipio": "João Pessoa",
    "estado": "PB",
    "cep": "58000-000",
    "cota": 10,
    "telefone": "(83) 99999-0001",
    "email": "ana.martins@example.com",
    "data_ingresso": "2024-03-10",
    "status": "ativo",
    "excluido": False,
}

COOPERADO_BRUNO = {
    **COOPERADO_ANA,
    "id": 2,
    "nome": "Bruno Lima",
    "cpf": "987.654.321-00",
    "rg": None,
    "orgao_expedidor": None,
    "complemento": None,
    "email": "bruno.lima@example.com",
}

COOPERADO_CARLOS = {
    **COOPERADO_ANA,
    "id": 3,
    "nome": "Carlos Souza",
    "cpf": "111.444.777-35",
    "email": "carlos.souza@example.com",
}

CARGO_ANALISTA = {
    "id": 1,
    "nome": "Analista",
    "descricao": "Analisa as operações",
    "status": "ativo",
}

CARGO_SUPERVISOR = {
    "id": 2,
    "nome": "Supervisor",
    "descricao": "Supervisiona as operações",
    "status": "ativo",
}

CARGO_ASSISTENTE = {
    "id": 3,
    "nome": "Assistente",
    "descricao": "Auxilia as operações",
    "status": "ativo",
}

ATRIBUICAO_ANALISTA_ATIVA = {
    "id": "V1",
    "cooperado_id": 1,
    "cargo_id": 1,
    "ativo": True,
    "data_atribuicao": "2025-08-01",
    "data_desatribuicao": None,
}

ATRIBUICAO_ANALISTA_INATIVA = {
    **ATRIBUICAO_ANALISTA_ATIVA,
    "ativo": False,
    "data_desatribuicao": "2025-08-11",
}

ATRIBUICAO_SUPERVISOR_ATIVA = {
    "id": "V2",
    "cooperado_id": 1,
    "cargo_id": 2,
    "ativo": True,
    "data_atribuicao": "2025-08-11",
    "data_desatribuicao": None,
}

ATRIBUICAO_BRUNO_SUPERVISOR = {
    "id": "V3",
    "cooperado_id": 2,
    "cargo_id": 2,
    "ativo": True,
    "data_atribuicao": "2025-08-12",
    "data_desatribuicao": None,
}

ATRIBUICAO_BRUNO_INATIVA = {
    **ATRIBUICAO_BRUNO_SUPERVISOR,
    "ativo": False,
    "data_atribuicao": "2025-08-01",
    "data_desatribuicao": "2025-08-10",
}

USINA_AURORA = {
    "id": 1,
    "nome": "Usina Aurora",
    "logradouro": "Rua das Acácias",
    "numero": "120",
    "complemento": "Galpão A",
    "bairro": "Centro",
    "municipio": "Conde",
    "estado": "PB",
    "cep": "58322-000",
    "potencia_instalada": 75.5,
    "status": "ativo",
    "descricao": "Unidade solar de referência",
    "data_instalacao": "2024-03-15",
}

USINA_HORIZONTE = {
    **USINA_AURORA,
    "id": 2,
    "nome": "Usina Horizonte",
    "logradouro": "Rodovia PB-101",
    "numero": "20",
    "complemento": "km 20",
    "municipio": "Mamanguape",
    "cep": "58280-000",
}

USINA_NASCENTE = {
    **USINA_AURORA,
    "id": 3,
    "nome": "Usina Nascente",
    "logradouro": "Rua do Sol",
    "numero": "50",
    "complemento": None,
    "bairro": "Centro",
    "municipio": "Patos",
    "cep": "58700-000",
    "descricao": None,
    "data_instalacao": None,
}

RATEIO_R1 = {
    "id": "RAT-2025-001",
    "usina_id": 1,
    "descricao": "Cota residencial Ana Martins",
}

RATEIO_R2 = {
    "id": "RAT-2025-002",
    "usina_id": 1,
    "descricao": "Cota comercial Cooperativa Sol",
}

ASSOCIACAO_A1 = {
    "id": "ASSOC-2025-001",
    "usina_id": 1,
    "cooperado_id": 1,
}


def copia(registro, **alteracoes):
    """Copia um registro sintético sem compartilhar estado entre testes."""

    resultado = deepcopy(registro)
    resultado.update(alteracoes)
    return resultado


def preparar_dados(diretorio, **colecoes):
    """Grava diretamente as seis coleções JSON do contrato de teste."""

    diretorio.mkdir(parents=True, exist_ok=True)
    for nome, arquivo in ARQUIVOS_JSON.items():
        registros = deepcopy(colecoes.get(nome, []))
        caminho = diretorio / arquivo
        caminho.write_text(
            json.dumps(registros, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
