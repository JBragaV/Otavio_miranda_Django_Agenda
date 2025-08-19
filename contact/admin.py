from django.contrib import admin

from contact.models import Contact, Category


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = 'id', 'first_name', 'last_name', 'phone', 'created_date', 'show'
    ordering = 'id',
    search_fields = 'id', 'first_name', 'phone',
    list_editable = 'show',
    list_per_page = 10
    list_display_links = 'id', 'first_name',


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = 'id', 'name',
    ordering = 'id',
    search_fields = 'id', 'name',
    list_per_page = 10
    list_display_links = 'id', 'name',
