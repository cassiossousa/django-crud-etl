from catalog.models import Product


class ProductLoader:
    """
    Loads transformed product data into the database.
    """

    def load(self, data: dict) -> Product:
        product, _ = Product.objects.update_or_create(
            sku=data["sku"],
            defaults=data,
        )
        return product