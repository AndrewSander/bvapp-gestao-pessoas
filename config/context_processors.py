"""Contexto visual compartilhado pelo painel administrativo."""


def painel(request):
    return {
        "perfil_atual": request.COOKIES.get("bvapp_perfil", "administrador"),
        "caminho_atual": request.path,
    }
