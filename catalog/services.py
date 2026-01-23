from catalog.repositories import ProductRepository
from catalog.models import Product


class ProductService:
    """
    Application-level business logic for Products.
    """

    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def list_products(self):
        return self.repository.get_all()

    def get_product(self, product_id: int) -> Product:
        product = self.repository.get_by_id(product_id)
        if not product:
            raise ValueError("Product not found")
        return product

    def create_product(self, data: dict) -> Product:
        return self.repository.create(data)

    def update_product(self, product_id: int, data: dict) -> Product:
        product = self.get_product(product_id)
        return self.repository.update(product, data)

    def delete_product(self, product_id: int) -> None:
        product = self.get_product(product_id)
        self.repository.delete(product)