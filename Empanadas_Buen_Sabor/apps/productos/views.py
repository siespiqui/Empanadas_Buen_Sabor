from django.db.models import Q
from django.shortcuts import render
from .models import Categoria, Producto


def lista_productos(request):
    """Lista productos disponibles, filtra por categoría activa y busca por texto."""
    categoria_raw = request.GET.get("categoria", "").strip()
    busqueda = request.GET.get("q", "").strip()

    categorias = Categoria.objects.filter(estado=True)
    productos = (
        Producto.objects.filter(disponible=True, categoria__estado=True)
        .select_related("categoria")
    )

    categoria_seleccionada = None
    if categoria_raw:
        try:
            categoria_id = int(categoria_raw)
            if categorias.filter(id=categoria_id).exists():
                productos = productos.filter(categoria_id=categoria_id)
                categoria_seleccionada = categoria_id
        except (ValueError, TypeError):
            categoria_seleccionada = None

    if busqueda:
        productos = productos.filter(
            Q(nombre__icontains=busqueda)
            | Q(descripcion__icontains=busqueda)
            | Q(categoria__nombre__icontains=busqueda)
        )

    context = {
        "productos": productos,
        "categorias": categorias,
        "categoria_seleccionada": categoria_seleccionada,
        "busqueda": busqueda,
    }
    return render(request, "productos/index.html", context)