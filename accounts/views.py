from django.shortcuts import render, redirect

# Usuarios harcodeados
USERS = {
    "juan": "1234",
    "pedro": "4567",
    "maria": "7890"
}

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if username in USERS and USERS[username] == password:
            request.session["user"] = username
            return redirect("panel")   # <-- 🚀 REDIRECCIÓN FINAL
        else:
            return render(request, "accounts/login.html", {"error": "Credenciales inválidas"})

    return render(request, "accounts/login.html")


def logout_view(request):
    request.session.flush()
    return redirect("login")


def register(request):
    return render(request, "accounts/register.html")
