from django.shortcuts import render, redirect
from django.contrib import messages
from django.conf import settings
from .models import Perfume, Order
from .utils import verify_recaptcha, send_telegram_order


def index(request):
    perfumes = Perfume.objects.filter(is_available=True)

    if request.method == "POST":
        recaptcha_token = request.POST.get("g-recaptcha-response")
        if not verify_recaptcha(recaptcha_token):
            messages.error(request, "Xavfsizlik tekshiruvidan o'tib bo'lmadi. Qayta urinib ko'ring.")
            return redirect("index")

        customer_name = request.POST.get("customer_name", "").strip()
        phone = request.POST.get("phone", "").strip()
        selected_ids = request.POST.getlist("perfumes")

        if not phone or not selected_ids:
            messages.error(request, "Iltimos, telefon raqamingizni kiriting va kamida bitta atir tanlang.")
            return redirect("index")

        selected_perfumes = Perfume.objects.filter(id__in=selected_ids, is_available=True)
        if not selected_perfumes.exists():
            messages.error(request, "Tanlangan atirlar topilmadi.")
            return redirect("index")

        order = Order.objects.create(customer_name=customer_name, phone=phone)
        order.perfumes.set(selected_perfumes)

        send_telegram_order(order)
        messages.success(request, "Buyurtmangiz qabul qilindi! Tez orada bog'lanamiz.")
        return redirect("index")

    context = {
        "perfumes": perfumes,
        "recaptcha_public_key": settings.RECAPTCHA_PUBLIC_KEY,
    }
    return render(request, "store/index.html", context)