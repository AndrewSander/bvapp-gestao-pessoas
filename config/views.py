from django.shortcuts import redirect, render


def inicio(request):
    return render(request, "inicio.html")


def selecionar_perfil(request):
    perfil = request.GET.get("perfil", "administrador")
    permitidos = {"administrador", "gestor", "financeiro", "tecnico", "cooperado"}
    if perfil not in permitidos:
        perfil = "administrador"
    resposta = redirect("inicio")
    resposta.set_cookie("bvapp_perfil", perfil, path="/")
    return resposta
