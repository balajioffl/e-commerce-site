
from django.contrib import admin
from .models import Product, Order

admin.site.site_header = "🛍️ MyStore Admin"
admin.site.site_title = "MyStore Admin Portal"
admin.site.index_title = "Welcome to MyStore Administration"

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price', 'description', 'image')
    search_fields = ('name', 'description')
    list_filter = ('price',)
    ordering = ('id',)
    list_per_page = 6

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'product', 'quantity', 'date', 'total_price_display')
    search_fields = ('user__username', 'product__name')
    list_filter = ('date', 'product')
    ordering = ('-date',)
    list_per_page = 6

    def total_price_display(self, obj):
        return f"₹{obj.total_price():,.2f}"
    total_price_display.short_description = 'Total Price'
