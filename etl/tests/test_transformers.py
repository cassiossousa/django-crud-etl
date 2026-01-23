from decimal import Decimal

from django.test import SimpleTestCase

from etl.transform.product import ProductTransformer


class ProductTransformerTest(SimpleTestCase):
    def test_transform_external_product_data(self):
        raw = {
            "product_name": "  Notebook Dell ",
            "product_category": "ELECTRONICS",
            "unit_price": "4500,99",
            "product_code": "dell-ntb-001",
            "active": "yes",
        }

        transformer = ProductTransformer()
        result = transformer.transform(raw)

        self.assertEqual(result["name"], "Notebook Dell")
        self.assertEqual(result["category"], "electronics")
        self.assertEqual(result["price"], Decimal("4500.99"))
        self.assertEqual(result["sku"], "dell-ntb-001")
        self.assertTrue(result["is_active"])
