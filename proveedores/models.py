from django.db import models
class Proveedor(models.Model):

    nombre = models.CharField(max_length=100)

    correo_contacto = models.EmailField(unique=True)

    def __str__(self):
        return self.nombre

