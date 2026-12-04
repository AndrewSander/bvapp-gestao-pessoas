"""Views didáticas para o RF02003, usando perfis simulados por cookie."""

from pathlib import Path

from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import redirect, render

from core.storage import JsonStorage
from .atribuicoes import (
    AtribuicaoError,
    AtribuicaoDuplicadaError,
    AtribuicaoService,
)


def _storages():
    diretorio = Path(settings.JSON_DATA_DIR)
    return (
        JsonStorage(diretorio, "atribuicoes.json"),
        JsonStorage(diretorio, "cooperados.json"),
        JsonStorage(diretorio, "cargos.json"),
    )


def _service():
    return AtribuicaoService(*_storages())


def _perfil(request):
    return request.COOKIES.get("bvapp_perfil", "administrador")


def _permitido(request):
    return _perfil(request) in {"administrador", "gestor"}


def _negado(request):
    return render(request, "atribuicoes/acesso_negado.html", status=403)


def _cooperados():
    return _storages()[1].read_all()


def _cargos():
    return _storages()[2].read_all()


def _cooperado(cooperado_id):
    for item in _cooperados():
        if str(item.get("id")) == str(cooperado_id):
            return item
    return None


def _cargo_nomes(registros):
    nomes = {str(item.get("id")): item.get("nome", "") for item in _cargos()}
    resultado = []
    for item in registros:
        item = dict(item)
        item["cargo_nome"] = nomes.get(str(item.get("cargo_id")), "Cargo inexistente")
        item["data_desatribuicao_display"] = _data(item.get("data_desatribuicao"))
        resultado.append(item)
    return resultado


def _data(valor):
    return f"{valor[8:10]}/{valor[5:7]}/{valor[:4]}" if valor else ""


def lista(request):
    if not _permitido(request):
        return _negado(request)
    termo = request.GET.get("pesquisa", "").casefold()
    registros = [
        item for item in _cooperados()
        if not termo or termo in str(item.get("nome", "")).casefold()
    ]
    mensagem = "Nenhuma cooperada encontrada." if termo and not registros else ""
    return render(request, "atribuicoes/lista.html", {"registros": registros, "pesquisa": termo, "mensagem": mensagem})


def detalhes(request, cooperado_id):
    if not _permitido(request):
        return _negado(request)
    cooperado = _cooperado(cooperado_id)
    if not cooperado:
        return HttpResponse("Cooperado não encontrado", status=404)
    vinculos = _cargo_nomes(_service().listar_por_cooperado(cooperado_id))
    return render(request, "atribuicoes/detalhes.html", {
        "cooperado": cooperado,
        "vinculos": vinculos,
        "mensagem": request.COOKIES.get("bvapp_mensagem", ""),
    })


def _formulario(request, cooperado_id, substituir=False, mensagem="", cargos=None):
    cooperado = _cooperado(cooperado_id)
    if not cooperado:
        return HttpResponse("Cooperado não encontrado", status=404)
    return render(request, "atribuicoes/form.html", {
        "cooperado": cooperado,
        "cargos": cargos if cargos is not None else _cargos(),
        "substituir": substituir,
        "mensagem": mensagem,
    })


def _erro(erro):
    if isinstance(erro, AtribuicaoDuplicadaError):
        return "Este cargo já está ativo para a cooperada."
    return str(erro)


def _operacao(request, cooperado_id, substituir=False):
    if not _permitido(request):
        return _negado(request)
    if request.method == "GET":
        return _formulario(request, cooperado_id, substituir=substituir)
    cargo_id = request.POST.get("cargo", "")
    try:
        if substituir:
            _service().substituir(cooperado_id, cargo_id)
            mensagem = "Cargo substituído com sucesso."
        else:
            _service().atribuir(cooperado_id, cargo_id)
            mensagem = "Cargo atribuído com sucesso."
    except AtribuicaoError as erro:
        return _formulario(request, cooperado_id, substituir=substituir, mensagem=_erro(erro))
    response = redirect("atribuicoes-detalhes", cooperado_id=cooperado_id)
    response.set_cookie("bvapp_mensagem", mensagem)
    return response


def novo(request, cooperado_id):
    if request.method == "GET" and request.GET.get("pesquisa_cargo"):
        termo = request.GET["pesquisa_cargo"].casefold()
        encontrados = [item for item in _cargos() if termo in item.get("nome", "").casefold()]
        if not encontrados:
            return _formulario(request, cooperado_id, mensagem="Nenhum cargo encontrado.", cargos=[])
        return _formulario(request, cooperado_id, cargos=encontrados)
    return _operacao(request, cooperado_id)


def substituir(request, cooperado_id):
    if request.method == "GET" and request.GET.get("pesquisa_cargo"):
        termo = request.GET["pesquisa_cargo"].casefold()
        encontrados = [item for item in _cargos() if termo in item.get("nome", "").casefold()]
        if not encontrados:
            return _formulario(request, cooperado_id, substituir=True, mensagem="Nenhum cargo encontrado.", cargos=[])
        return _formulario(request, cooperado_id, substituir=True, cargos=encontrados)
    return _operacao(request, cooperado_id, substituir=True)


def historico(request, cooperado_id):
    if not _permitido(request):
        return _negado(request)
    cooperado = _cooperado(cooperado_id)
    if not cooperado:
        return HttpResponse("Cooperado não encontrado", status=404)
    return render(request, "atribuicoes/historico.html", {
        "cooperado": cooperado,
        "vinculos": _cargo_nomes(_service().historico(cooperado_id)),
    })
