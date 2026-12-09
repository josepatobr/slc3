import json

from django.contrib.auth.hashers import check_password, make_password
from django.http import JsonResponse
from django.shortcuts import render

from .models import UserSingUp


def singup(request):
    if request.method == "GET":
        return render(request, "cadastro.html")

    if request.method == "POST":
        try:
            data = json.loads(request.body)
            name = (data.get("name") or "").strip()
            email = (data.get("email") or "").strip().lower()
            password = data.get("password") or ""

            if not name or not email or not password:
                return JsonResponse(
                    {"sucesso": False, "erro": "Preencha todos os campos."},
                    status=400,
                )

            if len(name) < 3:
                return JsonResponse(
                    {"sucesso": False, "erro": "O nome precisa de pelo menos 3 caracteres."},
                    status=400,
                )

            if len(password) < 6:
                return JsonResponse(
                    {"sucesso": False, "erro": "A senha precisa de pelo menos 6 caracteres."},
                    status=400,
                )

            if UserSingUp.objects.filter(email=email).exists():
                return JsonResponse(
                    {"sucesso": False, "erro": "Este e-mail já está sendo usado em outra conta."},
                    status=400,
                )

            user = UserSingUp(
                name=name,
                email=email,
                password=make_password(password),
            )
            user.save()
            return JsonResponse({"sucesso": True})

        except Exception as e:
            return JsonResponse({"sucesso": False, "erro": str(e)}, status=500)

    return JsonResponse({"sucesso": False, "erro": "Método não permitido."}, status=405)


def login(request):
    if request.method == "GET":
        return render(request, "login.html")

    if request.method == "POST":
        try:
            data = json.loads(request.body)
            email = (data.get("email") or "").strip().lower()
            password = data.get("password") or ""

            if not email or not password:
                return JsonResponse(
                    {"sucesso": False, "erro": "Informe e-mail e senha."},
                    status=400,
                )

            try:
                user = UserSingUp.objects.get(email=email)
            except UserSingUp.DoesNotExist:
                return JsonResponse(
                    {"sucesso": False, "erro": "Credenciais inválidas."},
                    status=401,
                )

            if not check_password(password, user.password):
                return JsonResponse(
                    {"sucesso": False, "erro": "Credenciais inválidas."},
                    status=401,
                )

            request.session["user_singup_id"] = user.id
            request.session["user_singup_name"] = user.name
            return JsonResponse({"sucesso": True})

        except Exception as e:
            return JsonResponse({"sucesso": False, "erro": str(e)}, status=500)

    return JsonResponse({"sucesso": False, "erro": "Método não permitido."}, status=405)