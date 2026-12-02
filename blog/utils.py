import requests
from django.conf import settings

def verify_recaptcha(token: str) -> bool:
    if not token:
        return False
    url = "https://www.google.com/recaptcha/api/siteverify"
    payload = {
        "secret": settings.RECAPTCHA_PRIVATE_KEY,
        "response": token,
    }
    try:
        res = requests.post(url, data=payload, timeout=5)
        result = res.json()
        return result.get("success", False) and result.get("score", 0) >= 0.5
    except requests.RequestException:
        return False


def send_telegram_order(order) -> None:
    bot_token = settings.TG_BOT_TOKEN
    chat_id = settings.TG_ADMIN_ID
    if not bot_token or not chat_id:
        return

    perfumes_list = "\n".join(
        [f"• {p.name} ({p.price:,} so'm)" for p in order.perfumes.all()]
    )
    total = f"{order.total_price():,}".replace(",", " ")
    customer = order.customer_name if order.customer_name else "Ko'rsatilmagan"

    text = (
        f"🛍 <b>Yangi buyurtma! (#{order.id})</b>\n\n"
        f"👤 <b>Mijoz:</b> {customer}\n"
        f"📞 <b>Telefon:</b> {order.phone}\n\n"
        f"🧴 <b>Tanlangan atirlar:</b>\n{perfumes_list}\n\n"
        f"💰 <b>Jami summa:</b> {total} so'm"
    )

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML",
    }
    try:
        requests.post(url, json=payload, timeout=5)
    except requests.RequestException:
        pass