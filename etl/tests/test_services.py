from django.test import TestCase

from catalog.models import Product
from etl.transformers import ProductTransformer
from etl.loaders import ProductLoader
from etl.services import ProductImportService


class ProductETLServiceTest(TestCase):
    def test_import_product_creates_record(self):
        raw = {
            "product_name": "Mouse",
            "product_category": "ACCESSORIES",
            "unit_price": "99,90",
            "product_code": "mouse-001",
            "active": "yes",
        }

        service = ProductImportService(
            transformer=ProductTransformer(),
            loader=ProductLoader(),
        )

        product = service.import_product(raw)

        self.assertEqual(Product.objects.count(), 1)
        self.assertEqual(product.name, "Mouse")
        self.assertEqual(product.category, "accessories")
        self.assertEqual(product.sku, "mouse-001")
        self.assertTrue(product.is_active)

    def test_import_product_updates_existing_record(self):
        Product.objects.create(
            name="Old Mouse",
            category="old",
            price=50,
            sku="mouse-001",
            is_active=False,
        )

        raw = {
            "product_name": "New Mouse",
            "product_category": "ACCESSORIES",
            "unit_price": "120,00",
            "product_code": "mouse-001",
            "active": "yes",
        }

        service = ProductImportService(
            transformer=ProductTransformer(),
            loader=ProductLoader(),
        )

        product = service.import_product(raw)

        self.assertEqual(Product.objects.count(), 1)
        self.assertEqual(product.name, "New Mouse")
        self.assertEqual(product.price, 120)
        self.assertTrue(product.is_active)