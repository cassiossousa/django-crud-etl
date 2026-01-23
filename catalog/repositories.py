from typing import List, Optional
from catalog.models import Product


class ProductRepository:
    """
    Handles database access for Product entities.
    """

    def get_all(self) -> List[Product]:
        return list(Product.objects.all())

    def get_by_id(self, product_id: int) -> Optional[Product]:
        return Product.objects.filter(id=product_id).first()

    def create(self, data: dict) -> Product:
        return Product.objects.create(**data)

    def update(self, product: Product, data: dict) -> Product:
        for field, value in data.items():
            setattr(product, field, value)
        product.save()
        return product

    def delete(self, product: Product) -> None:
        product.delete()