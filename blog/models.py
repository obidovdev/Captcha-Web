from django.db import models

class Perfume(models.Model):
    name = models.CharField(max_length=150, verbose_name="Atir nomi")
    brand = models.CharField(max_length=100, blank=True, verbose_name="Brend")
    price = models.PositiveIntegerField(verbose_name="Narxi (so'm)")
    image = models.ImageField(upload_to='perfumes/', blank=True, null=True, verbose_name="Rasmi")
    is_available = models.BooleanField(default=True, verbose_name="Sotuvda bormi")

    def __str__(self):
        return f"{self.brand} - {self.name}" if self.brand else self.name


class Order(models.Model):
    customer_name = models.CharField(max_length=100, blank=True, verbose_name="Mijoz ismi")
    phone = models.CharField(max_length=30, verbose_name="Telefon raqami")
    perfumes = models.ManyToManyField(Perfume, verbose_name="Tanlangan atirlar")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Buyurtma vaqti")

    def total_price(self):
        return sum(p.price for p in self.perfumes.all())

    def __str__(self):
        return f"Zakaz #{self.id} | {self.phone}"