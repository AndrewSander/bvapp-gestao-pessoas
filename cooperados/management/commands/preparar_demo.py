"""Carrega dados fictícios para uma apresentação local do BVapp."""

import json
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError


ARQUIVOS = (
    "cooperados.json",
    "cargos.json",
    "atribuicoes.json",
    "usinas.json",
    "rateios.json",
    "associacoes.json",
)


def cooperado(identificador, nome, cpf, email, status="ativo", cep="58000-000"):
    return {
        "id": identificador,
        "nome": nome,
        "data_nascimento": "1988-04-15",
        "nacionalidade": "brasileira",
        "estado_civil": "solteiro(a)",
        "cpf": cpf,
        "rg": None,
        "orgao_expedidor": None,
        "profissao": "profissional de energia solar",
        "logradouro": "Rua da Cooperativa",
        "numero": str(100 + identificador),
        "complemento": None,
        "bairro": "Centro",
        "municipio": "João Pessoa",
        "estado": "PB",
        "cep": cep,
        "cota": 10,
        "telefone": f"(83) 99999-{identificador:04d}",
        "email": email,
        "data_ingresso": "2023-02-10",
        "status": status,
        "excluido": False,
    }


def dados_demonstrativos():
    cooperados = [
        cooperado(1, "Ana Martins", "111.111.111-11", "ana.martins@example.com"),
        cooperado(2, "Bruno Lima", "222.222.222-22", "bruno.lima@example.com"),
        cooperado(3, "Carla Souza", "333.333.333-33", "carla.souza@example.com", "inativo"),
        cooperado(4, "Diego Alves", "444.444.444-44", "diego.alves@example.com", cep="58322-000"),
        cooperado(5, "Elisa Rocha", "555.555.555-55", "elisa.rocha@example.com", cep="58280-000"),
        cooperado(6, "Fábio Torres", "666.666.666-66", "fabio.torres@example.com", cep="58700-000"),
        cooperado(7, "Gisele Nunes", "777.777.777-77", "gisele.nunes@example.com"),
        cooperado(8, "Hugo Martins", "888.888.888-88", "hugo.martins@example.com", "inativo"),
    ]
    cargos = [
        {"id": 1, "nome": "Analista de Energia", "descricao": "Analisa projetos e indicadores de energia solar.", "status": "ativo"},
        {"id": 2, "nome": "Supervisor de Operações", "descricao": "Acompanha a operação das usinas cooperadas.", "status": "ativo"},
        {"id": 3, "nome": "Técnico de Campo", "descricao": "Realiza acompanhamento técnico em campo.", "status": "ativo"},
        {"id": 4, "nome": "Coordenador Administrativo", "descricao": "Coordena processos administrativos da cooperativa.", "status": "ativo"},
        {"id": 5, "nome": "Consultor de Projetos", "descricao": "Apoia estudos e novos projetos solares.", "status": "inativo"},
    ]
    atribuicoes = [
        {"id": "DEMO-V1", "cooperado_id": 1, "cargo_id": 1, "ativo": True, "data_atribuicao": "2024-01-15", "data_desatribuicao": None},
        {"id": "DEMO-V2", "cooperado_id": 1, "cargo_id": 4, "ativo": False, "data_atribuicao": "2023-02-10", "data_desatribuicao": "2024-01-14"},
        {"id": "DEMO-V3", "cooperado_id": 2, "cargo_id": 2, "ativo": True, "data_atribuicao": "2024-02-01", "data_desatribuicao": None},
        {"id": "DEMO-V4", "cooperado_id": 3, "cargo_id": 2, "ativo": True, "data_atribuicao": "2024-03-05", "data_desatribuicao": None},
        {"id": "DEMO-V5", "cooperado_id": 4, "cargo_id": 3, "ativo": True, "data_atribuicao": "2024-04-20", "data_desatribuicao": None},
    ]
    usinas = [
        {"id": 1, "nome": "Usina Sol Nascente", "logradouro": "Rua das Acácias", "numero": "120", "complemento": "Galpão A", "bairro": "Centro", "municipio": "Conde", "estado": "PB", "cep": "58322-000", "potencia_instalada": 75.5, "status": "ativo", "descricao": "Unidade solar de referência.", "data_instalacao": "2024-03-15"},
        {"id": 2, "nome": "Usina Horizonte", "logradouro": "Rodovia PB-101", "numero": "20", "complemento": "km 20", "bairro": "Zona Rural", "municipio": "Mamanguape", "estado": "PB", "cep": "58280-000", "potencia_instalada": 120.0, "status": "ativo", "descricao": "Unidade de geração compartilhada.", "data_instalacao": "2023-08-10"},
        {"id": 3, "nome": "Usina Sertão Azul", "logradouro": "Rua do Sol", "numero": "50", "complemento": None, "bairro": "Centro", "municipio": "Patos", "estado": "PB", "cep": "58700-000", "potencia_instalada": 60.0, "status": "inativo", "descricao": "Unidade em manutenção programada.", "data_instalacao": "2022-11-20"},
        {"id": 4, "nome": "Usina Cooperativa Central", "logradouro": "Avenida da União", "numero": "800", "complemento": None, "bairro": "Distrito Industrial", "municipio": "João Pessoa", "estado": "PB", "cep": "58000-000", "potencia_instalada": 95.0, "status": "ativo", "descricao": "Unidade central da cooperativa.", "data_instalacao": "2025-01-12"},
    ]
    rateios = [
        {"id": "DEMO-R1", "usina_id": 1, "descricao": "Cota residencial Ana Martins"},
        {"id": "DEMO-R2", "usina_id": 1, "descricao": "Cota residencial Bruno Lima"},
        {"id": "DEMO-R3", "usina_id": 2, "descricao": "Cota comercial da cooperativa"},
    ]
    associacoes = [
        {"id": "DEMO-A1", "usina_id": 1, "cooperado_id": 1},
        {"id": "DEMO-A2", "usina_id": 1, "cooperado_id": 2},
        {"id": "DEMO-A3", "usina_id": 2, "cooperado_id": 4},
    ]
    return {"cooperados.json": cooperados, "cargos.json": cargos, "atribuicoes.json": atribuicoes, "usinas.json": usinas, "rateios.json": rateios, "associacoes.json": associacoes}


def validar_dados(dados):
    ids = {nome: {item["id"] for item in registros} for nome, registros in dados.items()}
    for vinculo in dados["atribuicoes.json"]:
        if vinculo["cooperado_id"] not in ids["cooperados.json"] or vinculo["cargo_id"] not in ids["cargos.json"]:
            raise ValueError("Atribuição referencia cooperado ou cargo inexistente.")
    ativos = {}
    for vinculo in dados["atribuicoes.json"]:
        if vinculo["ativo"]:
            if vinculo["cooperado_id"] in ativos:
                raise ValueError("Existe mais de um vínculo ativo para um cooperado.")
            ativos[vinculo["cooperado_id"]] = vinculo["id"]
    for nome in ("rateios.json", "associacoes.json"):
        for registro in dados[nome]:
            if registro["usina_id"] not in ids["usinas.json"]:
                raise ValueError(f"{nome} referencia usina inexistente.")
            if nome == "associacoes.json" and registro["cooperado_id"] not in ids["cooperados.json"]:
                raise ValueError("Associação referencia cooperado inexistente.")


class Command(BaseCommand):
    help = "Prepara dados fictícios para demonstração local (use --reset para substituir os seis arquivos)."

    def add_arguments(self, parser):
        parser.add_argument("--reset", action="store_true", help="Remove somente os seis arquivos demonstrativos antes de recriá-los.")

    def handle(self, *args, **options):
        diretorio = Path(settings.JSON_DATA_DIR)
        dados = dados_demonstrativos()
        validar_dados(dados)
        existentes = [nome for nome in ARQUIVOS if (diretorio / nome).exists()]
        if existentes and not options["reset"]:
            raise CommandError("O diretório já possui dados: " + ", ".join(existentes) + ". Use --reset explicitamente para substituir apenas esses arquivos.")
        if options["reset"]:
            for nome in ARQUIVOS:
                caminho = diretorio / nome
                if caminho.exists():
                    caminho.unlink()
        diretorio.mkdir(parents=True, exist_ok=True)
        for nome, registros in dados.items():
            (diretorio / nome).write_text(json.dumps(registros, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        self.stdout.write(self.style.SUCCESS(f"Dados demonstrativos preparados em {diretorio} (8 cooperados, 5 cargos, 5 atribuições, 4 usinas, 3 rateios e 3 associações)."))
