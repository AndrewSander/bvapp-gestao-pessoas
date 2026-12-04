"""Views HTML do RF02015 com perfis didáticos."""

from pathlib import Path

from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import redirect, render

from core.storage import JsonStorage
from .services import DuplicidadeEnderecoError, DuplicidadeNomeError, UsinaError, UsinaService, ValidacaoUsinaError

CONSULTA_PERFIS = {"administrador", "financeiro", "cooperado"}
FORM_FIELDS = ("nome", "logradouro", "numero", "complemento", "bairro", "municipio", "estado", "cep", "potencia_instalada", "descricao", "data_instalacao", "status")


def _storages():
    diretorio = Path(settings.JSON_DATA_DIR)
    return (
        JsonStorage(diretorio, "usinas.json"),
        JsonStorage(diretorio, "rateios.json"),
        JsonStorage(diretorio, "associacoes.json"),
        JsonStorage(diretorio, "cooperados.json"),
    )


def _service():
    return UsinaService(*_storages()[:3])


def _perfil(request):
    return request.COOKIES.get("bvapp_perfil", "administrador")


def _acesso(request, consulta=False):
    return _perfil(request) in (CONSULTA_PERFIS if consulta else {"administrador"})


def _negado(request):
    return render(request, "usinas/acesso_negado.html", status=403)


def _dados(request, atual=None):
    return {campo: request.POST.get(campo, (atual or {}).get(campo, "")) for campo in FORM_FIELDS}


def _erro(erro):
    if isinstance(erro, DuplicidadeNomeError):
        return "Já existe uma usina com este nome."
    if isinstance(erro, DuplicidadeEnderecoError):
        return "Já existe uma usina neste endereço."
    if isinstance(erro, ValidacaoUsinaError):
        return f"{erro}."
    return str(erro)


def _detalhes(usina, mensagem=""):
    dados = dict(usina)
    potencia = float(dados.get("potencia_instalada", 0))
    dados["potencia_display"] = f"{potencia:g}".replace(".", ",") + " kW"
    return {"usina": dados, "mensagem": mensagem}


def lista(request):
    if not _acesso(request, consulta=True):
        return _negado(request)
    termo = request.GET.get("pesquisa", "")
    registros = _service().pesquisar(termo) if termo else _service().listar()
    for item in registros:
        item["potencia_display"] = f"{float(item.get('potencia_instalada', 0)):g}".replace(".", ",") + " kW"
    mensagem = "Nenhuma usina encontrada." if termo and not registros else request.COOKIES.get("bvapp_mensagem", "")
    return render(request, "usinas/lista.html", {"registros": registros, "pesquisa": termo, "pode_gerenciar": _acesso(request), "mensagem": mensagem})


def novo(request):
    if not _acesso(request):
        return _negado(request)
    dados = _dados(request)
    if request.method == "POST":
        try:
            _service().cadastrar(dados)
        except UsinaError as erro:
            return render(request, "usinas/form.html", {"titulo": "Cadastrar usina", "dados": dados, "mensagem": _erro(erro)})
        response = redirect("usinas-lista")
        response.set_cookie("bvapp_mensagem", "Usina cadastrada com sucesso.")
        return response
    return render(request, "usinas/form.html", {"titulo": "Cadastrar usina", "dados": dados})


def detalhes(request, usina_id):
    if not _acesso(request, consulta=True):
        return _negado(request)
    try:
        usina = _service().obter(usina_id)
    except UsinaError:
        return HttpResponse("Usina não encontrada", status=404)
    return render(request, "usinas/detalhes.html", _detalhes(usina, request.COOKIES.get("bvapp_mensagem", "")))


def editar(request, usina_id):
    if not _acesso(request):
        return _negado(request)
    try:
        atual = _service().obter(usina_id)
    except UsinaError:
        return HttpResponse("Usina não encontrada", status=404)
    dados = _dados(request, atual)
    if request.method == "POST":
        try:
            _service().atualizar(usina_id, dados)
        except UsinaError as erro:
            return render(request, "usinas/form.html", {"titulo": "Editar usina", "dados": dados, "mensagem": _erro(erro)})
        contexto = _detalhes(_service().obter(usina_id), "Usina atualizada com sucesso.")
        return render(request, "usinas/detalhes.html", contexto)
    return render(request, "usinas/form.html", {"titulo": "Editar usina", "dados": dados})


def status(request, usina_id):
    if not _acesso(request):
        return _negado(request)
    usina = _service().obter(usina_id)
    if request.method == "POST":
        novo_status = "inativo" if usina["status"] == "ativo" else "ativo"
        _service().alterar_status(usina_id, novo_status)
        mensagem = "Usina inativada com sucesso." if novo_status == "inativo" else "Usina reativada com sucesso."
        response = redirect("usinas-lista")
        response.set_cookie("bvapp_mensagem", mensagem)
        return response
    return render(request, "usinas/confirmacao.html", {"titulo": "Alterar status da usina"})


def rateios(request, usina_id):
    if not _acesso(request, consulta=True):
        return _negado(request)
    usina = _service().obter(usina_id)
    rateios = _service().rateios_associados(usina_id)
    associados = _storages()[3].read_all()
    nome = associados[0].get("nome", "") if associados else ""
    return render(request, "usinas/rateios.html", {"usina": usina, "rateios": rateios, "associado_nome": nome})


def associacoes(request, usina_id):
    if not _acesso(request, consulta=True):
        return _negado(request)
    usina = _service().obter(usina_id)
    return render(request, "usinas/associacoes.html", {"usina": usina, "associacoes": _service().associacoes_associadas(usina_id)})
