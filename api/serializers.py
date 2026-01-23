from catalog.models import Product


def product_to_dict(product: Product) -> dict:
    return {
        "id": product.id,
        "name": product.name,
        "category": product.category,
        "price": float(product.price),
        "sku": product.sku,
        "is_active": product.is_active,
    }