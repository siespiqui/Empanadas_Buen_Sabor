from django.contrib import admin
from .models import Categoria, Producto


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "estado", "fecha_creacion")
    list_filter = ("estado",)
    search_fields = ("nombre", "descripcion")


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "categoria", "precio", "disponible", "fecha_creacion")
    list_filter = ("disponible", "categoria")
    search_fields = ("nombre", "descripcion")