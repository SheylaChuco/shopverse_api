from django.urls import path
from .views import *

urlpatterns = [

    path(
        '',
        ProductoListCreateView.as_view()
    ),

    path(
        '<int:pk>/',
        ProductoDetailView.as_view()
    ),
]