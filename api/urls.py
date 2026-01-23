from django.urls import path

from api.views import product_detail_view, products_view

urlpatterns = [
    path("products/", products_view),
    path("products/<int:product_id>/", product_detail_view),
]
