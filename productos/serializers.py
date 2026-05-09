from rest_framework import serializers
from .models import Producto

class ProductoSerializer(serializers.ModelSerializer):

    proveedor_nombre = serializers.CharField(
        source='proveedor.nombre',
        read_only=True
    )

    class Meta:
        model = Producto
        fields = '__all__'