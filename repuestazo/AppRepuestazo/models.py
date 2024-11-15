from django.db import models
from django.contrib.auth.models import User  # Usamos el modelo de usuario de Django para la autenticación

# Tabla CategoriaProducto
class CategoriaProducto(models.Model):
    nombre = models.CharField(max_length=255)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre

# Tabla Producto
class Producto(models.Model):
    nombre = models.CharField(max_length=255)
    descripcion = models.TextField(blank=True, null=True)
    url_imagen = models.URLField(max_length=500, blank=True, null=True)
    categoria = models.ForeignKey(CategoriaProducto, on_delete=models.CASCADE, related_name='productos')

    def __str__(self):
        return self.nombre

# Tabla Tienda
class Tienda(models.Model):
    nombre = models.CharField(max_length=255)
    url_sitio_web = models.URLField(max_length=500, blank=True, null=True)

    def __str__(self):
        return self.nombre

# Tabla PrecioProducto
class PrecioProducto(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='precios')
    tienda = models.ForeignKey(Tienda, on_delete=models.CASCADE, related_name='precios')
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    url = models.URLField(max_length=500)

    def __str__(self):
        return f'{self.producto.nombre} - {self.tienda.nombre} - {self.precio}'

# Tabla HistorialPrecio
class HistorialPrecio(models.Model):
    precio_producto = models.ForeignKey(PrecioProducto, on_delete=models.CASCADE, related_name='historial')
    fecha = models.DateField(auto_now_add=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f'{self.precio_producto.producto.nombre} - {self.fecha} - {self.precio}'

# Tabla ReseñaUsuario
class ReseñaUsuario(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reseñas')
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='reseñas')
    calificacion = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)])  # Rango de 1 a 5 estrellas
    reseña = models.TextField(blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.usuario.username} - {self.producto.nombre} - {self.calificacion}'

# Tabla ListaDeseos
class ListaDeseos(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='lista_deseos')

    def __str__(self):
        return f'Lista de deseos de {self.usuario.username}'

# Tabla ItemListaDeseos
class ItemListaDeseos(models.Model):
    lista_deseos = models.ForeignKey(ListaDeseos, on_delete=models.CASCADE, related_name='items')
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='items_lista_deseos')
    fecha_agregado = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.producto.nombre} en la lista de {self.lista_deseos.usuario.username}'
