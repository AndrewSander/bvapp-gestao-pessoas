"""Views HTML do RF02002, com perfil didático selecionado por cookie."""

from pathlib import Path

from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import redirect, render

from core.storage import JsonStorage
from .services import (
    CooperadoError,
    CooperadoService,
    DuplicidadeCooperadoError,
    ValidacaoCooperadoError,
)


FORM_FIELDS = (
    "nome", "data_nascimento", "nacionalidade", "estado_civil", "cpf", "rg",
    "orgao_expedidor", "profissao", "logradouro", "numero", "complemento",
    "bairro", "municipio", "estado", "cep", "cota", "telefone", "email",
    "data_ingresso", "status",
)
CONSULTA_PERFIS = {"administrador", "financeiro", "tecnico"}


def _service():
    diretorio = Path(settings.JSON_DATA_DIR)
    return CooperadoService(
        JsonStorage(diretorio, "cooperados.json"),
        JsonStorage(diretorio, "atribuicoes.json"),
    )


def _perfil(request):
    return request.COOKIES.get("bvapp_perfil", "administrador")


def _acesso(request, *, consulta=False):
    perfil = _perfil(request)
    permitido = perfil in CONSULTA_PERFIS if consulta else perfil == "administrador"
    return permitido


def _negado(request):
    return render(request, "cooperados/acesso_negado.html", status=403)


def _mensagem(request, texto):
    return {"mensagem": texto}


def _form_values(registro=None):
    return {campo: (registro or {}).get(campo, "") for campo in FORM_FIELDS}


def lista(request):
    if not _acesso(request, consulta=True):
        return _negado(request)
    termo = request.GET.get("pesquisa", "")
    registros = _service().pesquisar(termo) if termo else _service().listar()
    contexto = {
        "registros": registros,
        "pesquisa": termo,
        "pode_gerenciar": _acesso(request),
        "mensagem": (
            "Nenhum cooperado encontrado" if termo and not registros
            else request.COOKIES.get("bvapp_mensagem", "")
        ),
    }
    return render(request, "cooperados/lista.html", contexto)


def _formulario(request, titulo, *, registro=None, mensagem="", status=200):
    return render(
        request,
        "cooperados/form.html",
        {
            "titulo": titulo,
            "registro": _form_values(registro),
            "mensagem": mensagem,
        },
        status=status,
    )


def _erro_form(request, titulo, dados, erro):
    if isinstance(erro, DuplicidadeCooperadoError):
        mensagem = str(erro)
    elif "Data de nascimento" in str(erro):
        mensagem = "Data de nascimento não pode ser futura"
    elif "CEP" in str(erro):
        mensagem = "CEP inválido"
    elif "Campo obrigatório" in str(erro):
        rotulos = {
            "data_nascimento": "Data de nascimento", "estado_civil": "Estado civil",
            "orgao_expedidor": "Órgão expedidor", "logradouro": "Logradouro",
            "numero": "Número", "complemento": "Complemento", "bairro": "Bairro",
            "municipio": "Município", "estado": "Estado", "cep": "CEP",
            "cota": "Cota", "telefone": "Telefone", "email": "Email",
            "data_ingresso": "Data de ingresso", "profissao": "Profissão",
            "nacionalidade": "Nacionalidade", "nome": "Nome", "cpf": "CPF",
            "status": "Status",
        }
        campo = rotulos.get(str(erro).split(": ", 1)[-1], str(erro))
        mensagem = f"{campo} é obrigatório"
    else:
        mensagem = str(erro)
    return _formulario(request, titulo, registro=dados, mensagem=mensagem, status=200)


def _dados_post(request):
    return {campo: request.POST.get(campo, "") for campo in FORM_FIELDS}


def novo(request):
    if not _acesso(request):
        return _negado(request)
    if request.method == "POST":
        dados = _dados_post(request)
        try:
            _service().cadastrar(dados)
        except (CooperadoError, ValueError) as erro:
            return _erro_form(request, "Cadastrar cooperado", dados, erro)
        resposta = redirect("cooperados-lista")
        resposta.set_cookie("bvapp_mensagem", "Cooperado cadastrado com sucesso")
        return resposta
    return _formulario(request, "Cadastrar cooperado")


def detalhes(request, cooperado_id):
    if not _acesso(request, consulta=True):
        return _negado(request)
    try:
        registro = _service().obter(cooperado_id)
    except CooperadoError:
        return HttpResponse("Cooperado não encontrado", status=404)
    atribuicoes = JsonStorage(Path(settings.JSON_DATA_DIR), "atribuicoes.json").read_all()
    cargos = {
        item["id"]: item["nome"]
        for item in JsonStorage(Path(settings.JSON_DATA_DIR), "cargos.json").read_all()
    }
    vinculos = [item for item in atribuicoes if item.get("cooperado_id") == cooperado_id]
    for vinculo in vinculos:
        vinculo["cargo_nome"] = cargos.get(vinculo.get("cargo_id"), "")
    return render(request, "cooperados/detalhes.html", {"registro": registro, "vinculos": vinculos})


def editar(request, cooperado_id):
    if not _acesso(request):
        return _negado(request)
    service = _service()
    try:
        atual = service.obter(cooperado_id)
    except CooperadoError:
        return HttpResponse("Cooperado não encontrado", status=404)
    if request.method == "POST":
        dados = _dados_post(request)
        try:
            service.atualizar(cooperado_id, dados)
        except (CooperadoError, ValueError) as erro:
            return _erro_form(request, "Editar cooperado", dados, erro)
        atualizado = service.obter(cooperado_id)
        return render(
            request,
            "cooperados/detalhes.html",
            {"registro": atualizado, "vinculos": [], "mensagem": "Cooperado atualizado com sucesso"},
        )
    return _formulario(request, "Editar cooperado", registro=atual)


def excluir(request, cooperado_id):
    if not _acesso(request):
        return _negado(request)
    if request.method == "POST":
        try:
            _service().excluir_logicamente(cooperado_id)
        except CooperadoError:
            return HttpResponse("Cooperado não encontrado", status=404)
        response = redirect("cooperados-lista")
        response.set_cookie("bvapp_mensagem", "Cooperado excluído com sucesso")
        return response
    return render(request, "cooperados/confirmacao.html", {"titulo": "Excluir cooperado", "acao": "excluir"})


def status(request, cooperado_id):
    if not _acesso(request):
        return _negado(request)
    service = _service()
    try:
        atual = service.obter(cooperado_id)
    except CooperadoError:
        return HttpResponse("Cooperado não encontrado", status=404)
    novo_status = "inativo" if atual.get("status") == "ativo" else "ativo"
    if request.method == "POST":
        try:
            service.alterar_status(cooperado_id, novo_status)
        except CooperadoError as erro:
            return HttpResponse(str(erro), status=400)
        atualizado = service.obter(cooperado_id)
        return render(
            request,
            "cooperados/detalhes.html",
            {
                "registro": atualizado,
                "vinculos": [],
                "mensagem": "Status do cooperado atualizado com sucesso",
            },
        )
    return render(request, "cooperados/confirmacao.html", {"titulo": "Alterar status do cooperado", "acao": "status"})
