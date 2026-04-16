from django.contrib import admin
from .models import Category, Transaction

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['icon', 'name', 'category_type', 'color']
    list_filter = ['category_type']

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['date', 'title', 'transaction_type', 'category', 'amount']
    list_filter = ['transaction_type', 'category', 'date']
    search_fields = ['title', 'note']
    date_hierarchy = 'date'
