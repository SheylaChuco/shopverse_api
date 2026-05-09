from rest_framework import generics, filters
from .models import Producto
from .serializers import ProductoSerializer

class ProductoListCreateView(generics.ListCreateAPIView):

    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer

    filter_backends = [filters.SearchFilter]

    search_fields = ['nombre']


class ProductoDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer