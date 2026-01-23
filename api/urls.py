from django.urls import path
from api.views import products_view, product_detail_view

urlpatterns = [
    path("products/", products_view),
    path("products/<int:product_id>/", product_detail_view),
]