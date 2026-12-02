# Essence & Aroma — Perfume Mini-Store (Django)

A clean, single-page perfume mini-store built with **Django** and **uv**, protected against automated form submissions with **Google reCAPTCHA v3**, and integrated with a **Telegram Bot** for instant order notifications.

## Features

* **Perfume Catalog:** Manage perfumes, brands, prices, availability, and images via the Django Admin panel.
* **Interactive Selection & Live Total:** Click perfume cards or checkboxes to select items and calculate the order total dynamically in the browser.
* **Google reCAPTCHA v3 Protection:** Generates a client-side token on form submission and verifies `success` and `score` (`>= 0.5`) server-side before saving an order.
* **Instant Telegram Notifications:** Sends formatted order details (customer name, phone number, selected perfumes, and total price) to the admin Telegram chat.
* **Environment-Based Secrets:** Keeps sensitive keys and tokens in `.env` (with `.env.example` provided as a template).

## Project Structure

```text
perfume-store/
├── config/
│   ├── settings.py
│   └── urls.py
├── store/
│   ├── migrations/
│   ├── templates/
│   │   └── store/
│   │       └── index.html
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   ├── utils.py
│   └── views.py
├── .env.example
├── .gitignore
├── manage.py
└── pyproject.toml





Setup & Installation
Clone and install dependencies with uv

Bash
git clone <your-repo-url>
cd perfume-store
uv sync







## 👨‍💻 Author

**Sardorbek Obidov** (`@obidovdev`) — Backend & Systems Engineer  
🌐 **Portfolio:** [obidovdev.uz](https://obidovdev.uz)  
💬 **Telegram:** [@srdpy](https://t.me/srdpy)  
🐙 **GitHub:** [@obidovdev](https://github.com/obidovdev)
