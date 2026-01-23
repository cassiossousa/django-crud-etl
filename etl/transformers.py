from decimal import Decimal


class ProductTransformer:
    """
    Transforms raw external product data into the internal Product schema.
    """

    def transform(self, raw: dict) -> dict:
        return {
            "name": raw["product_name"].strip(),
            "category": raw["product_category"].lower(),
            "price": Decimal(raw["unit_price"].replace(",", ".")),
            "sku": raw["product_code"],
            "is_active": raw["active"].strip().lower() in { "yes", "true" },
        }