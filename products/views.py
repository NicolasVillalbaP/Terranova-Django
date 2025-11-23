from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Appointment, Payment
from django.utils import timezone
from django.urls import reverse
from datetime import datetime

def product_list(request):
    products = Product.objects.all()
    return render(request, "products/list.html", {"products": products})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "products/detail.html", {"product": product})


def create_appointment(request, product_id):
    # requiere usuario en session
    username = request.session.get("user")
    if not username:
        return redirect('login')

    product = get_object_or_404(Product, pk=product_id)

    if request.method == 'POST':
        date = request.POST.get('date')
        time = request.POST.get('time')
        note = request.POST.get('note', '')

        # parsear
        date_obj = datetime.strptime(date, "%Y-%m-%d").date()
        time_obj = datetime.strptime(time, "%H:%M").time()

        appt = Appointment.objects.create(
            username=username,
            product=product,
            date=date_obj,
            time=time_obj,
            note=note,
            status='Pendiente'
        )
        return redirect('payment_view', appointment_id=appt.id)

    return render(request, "products/appointment.html", {"product": product})


def payment_view(request, appointment_id):
    username = request.session.get("user")
    if not username:
        return redirect('login')

    appt = get_object_or_404(Appointment, pk=appointment_id)
    if request.method == 'POST':
        method = request.POST.get('method')
        reference = request.POST.get('reference', '')
        amount = request.POST.get('amount')

        Payment.objects.create(
            appointment=appt,
            amount=amount,
            method=method,
            reference=reference,
            status='Completado'
        )
        appt.status = 'Confirmada'
        appt.save()
        return redirect('panel')

    return render(request, "products/payment.html", {"appointment": appt})


def panel(request):
    username = request.session.get("user")
    if not username:
        return redirect('login')

    products = Product.objects.all()
    appointments = Appointment.objects.filter(username=username).order_by('-created_at')
    payments = Payment.objects.filter(appointment__username=username).order_by('-created_at')
    return render(request, "products/panel.html", {
        "products": products,
        "appointments": appointments,
        "payments": payments,
        "username": username,
    })
