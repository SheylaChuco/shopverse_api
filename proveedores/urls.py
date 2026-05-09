from django.urls import path
from .views import *

urlpatterns = [

    path(
        '',
        ProveedorListCreateView.as_view()
    ),

    path(
        '<int:pk>/',
        ProveedorDetailView.as_view()
    ),
]