from api.models import Product
from api.repositories import ProductRepository


class ProductService:
    """Application-level business logic for Products."""

    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def list_products(self):
        """Lists all products in the database."""
        return self.repository.get_all()

    def get_product(self, product_id: int) -> Product:
        """Gets all details of a product by its ID."""
        product = self.repository.get_by_id(product_id)
        if not product:
            raise ValueError("Product not found")
        return product

    def create_product(self, data: dict) -> Product:
        """Creates a product based on the input data."""
        return self.repository.create(data)

    def update_product(self, product_id: int, data: dict) -> Product:
        """Finds a product by its ID, then updates it with input data."""
        product = self.get_product(product_id)
        return self.repository.update(product, data)

    def delete_product(self, product_id: int) -> None:
        """Finds a product by its ID, then deletes it from the database."""
        product = self.get_product(product_id)
        self.repository.delete(product)
