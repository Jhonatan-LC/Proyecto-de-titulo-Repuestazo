from django.contrib import admin

from .models import CategoriaProducto, Producto, Tienda, PrecioProducto, HistorialPrecio, ReseñaUsuario, ListaDeseos, ItemListaDeseos

admin.site.register(CategoriaProducto)
admin.site.register(Producto)
admin.site.register(Tienda)
admin.site.register(PrecioProducto)
admin.site.register(HistorialPrecio)
admin.site.register(ReseñaUsuario)
admin.site.register(ListaDeseos)
admin.site.register(ItemListaDeseos)
