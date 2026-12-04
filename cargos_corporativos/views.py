"""Views HTML do RF02018 com perfis acadêmicos simulados."""

from pathlib import Path

from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import redirect, render

from core.storage import JsonStorage
from .services import CargoError, CargoService, DuplicidadeCargoError, ValidacaoCargoError


CONSULTA_PERFIS = {"administrador", "gestor", "financeiro"}


def _service():
    diretorio = Path(settings.JSON_DATA_DIR)
    return CargoService(
        JsonStorage(diretorio, "cargos.json"),
        JsonStorage(diretorio, "atribuicoes.json"),
        JsonStorage(diretorio, "cooperados.json"),
    )


def _perfil(request):
    return request.COOKIES.get("bvapp_perfil", "administrador")


def _acesso(request, consulta=False):
    perfil = _perfil(request)
    return perfil in CONSULTA_PERFIS if consulta else perfil in {"administrador", "gestor"}


def _negado(request):
    return render(request, "cargos/acesso_negado.html", status=403)


def _form(request, titulo, valores=None, mensagem=""):
    return render(
        request,
        "cargos/form.html",
        {"titulo": titulo, "valores": valores or {"nome": "", "descricao": ""}, "mensagem": mensagem},
    )


def _erro(erro):
    if isinstance(erro, DuplicidadeCargoError):
        return "Nome de cargo já cadastrado."
    if isinstance(erro, ValidacaoCargoError):
        return str(erro) + "."
    return str(erro)


def lista(request):
    if not _acesso(request, consulta=True):
        return _negado(request)
    termo = request.GET.get("pesquisa", "")
    service = _service()
    registros = service.pesquisar(termo) if termo else service.listar()
    mensagem = (
        "Nenhum cargo encontrado." if termo and not registros
        else request.COOKIES.get("bvapp_mensagem", "")
    )
    return render(
        request,
        "cargos/lista.html",
        {"registros": registros, "pesquisa": termo, "pode_gerenciar": _acesso(request), "mensagem": mensagem},
    )


def novo(request):
    if not _acesso(request):
        return _negado(request)
    dados = {"nome": request.POST.get("nome", ""), "descricao": request.POST.get("descricao", "")}
    if request.method == "POST":
        try:
            _service().cadastrar(dados)
        except (CargoError, ValueError) as erro:
            return _form(request, "Cadastrar cargo corporativo", dados, _erro(erro))
        response = redirect("cargos-lista")
        response.set_cookie("bvapp_mensagem", "Cargo cadastrado com sucesso.")
        return response
    return _form(request, "Cadastrar cargo corporativo")


def _detalhes_context(cargo_id):
    service = _service()
    cargo = service.obter(cargo_id)
    return {"cargo": cargo, "associados": service.associados(cargo_id), "historico": service.historico(cargo_id)}


def detalhes(request, cargo_id):
    if not _acesso(request, consulta=True):
        return _negado(request)
    try:
        contexto = _detalhes_context(cargo_id)
    except CargoError:
        return HttpResponse("Cargo não encontrado", status=404)
    contexto["mensagem"] = request.COOKIES.get("bvapp_mensagem", "")
    return render(request, "cargos/detalhes.html", contexto)


def editar(request, cargo_id):
    if not _acesso(request):
        return _negado(request)
    service = _service()
    try:
        atual = service.obter(cargo_id)
    except CargoError:
        return HttpResponse("Cargo não encontrado", status=404)
    dados = {"nome": request.POST.get("nome", atual["nome"]), "descricao": request.POST.get("descricao", atual["descricao"])}
    if request.method == "POST":
        try:
            service.atualizar(cargo_id, dados)
        except (CargoError, ValueError) as erro:
            return _form(request, "Editar cargo corporativo", dados, _erro(erro))
        contexto = _detalhes_context(cargo_id)
        contexto["mensagem"] = "Cargo atualizado com sucesso."
        return render(request, "cargos/detalhes.html", contexto)
    return _form(request, "Editar cargo corporativo", atual)


def status(request, cargo_id):
    if not _acesso(request):
        return _negado(request)
    service = _service()
    try:
        cargo = service.obter(cargo_id)
    except CargoError:
        return HttpResponse("Cargo não encontrado", status=404)
    if request.method == "POST":
        service.alterar_status(cargo_id, "inativo" if cargo["status"] == "ativo" else "ativo")
        contexto = _detalhes_context(cargo_id)
        contexto["mensagem"] = "Status do cargo atualizado com sucesso."
        return render(request, "cargos/detalhes.html", contexto)
    return render(request, "cargos/confirmacao.html", {"titulo": "Alterar status do cargo"})


def historico(request, cargo_id):
    if not _acesso(request, consulta=True):
        return _negado(request)
    try:
        contexto = _detalhes_context(cargo_id)
    except CargoError:
        return HttpResponse("Cargo não encontrado", status=404)
    contexto["historico_pagina"] = True
    return render(request, "cargos/historico.html", contexto)
