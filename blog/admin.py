from django.contrib import admin
from .models import Perfume, Order

@admin.register(Perfume)
class PerfumeAdmin(admin.ModelAdmin):
    list_display = ('name', 'brand', 'price', 'is_available')
    list_filter = ('is_available', 'brand')
    search_fields = ('name', 'brand')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'phone', 'get_perfumes', 'total_price', 'created_at')
    readonly_fields = ('created_at',)

    def get_perfumes(self, obj):
        return ", ".join([p.name for p in obj.perfumes.all()])
    get_perfumes.short_description = "Atirlar"