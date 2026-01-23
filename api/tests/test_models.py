from django.test import TestCase

from api.models import Product


class ProductModelTest(TestCase):
    def test_create_product(self):
        product = Product.objects.create(
            name="Keyboard",
            category="accessories",
            price=199.90,
            sku="kbd-001",
            is_active=True,
        )

        self.assertEqual(Product.objects.count(), 1)
        self.assertEqual(product.name, "Keyboard")
        self.assertTrue(product.is_active)

    def test_str_representation(self):
        product = Product.objects.create(
            name="Mouse",
            category="accessories",
            price=99.90,
            sku="mse-001",
            is_active=True,
        )

        self.assertEqual(str(product), "Mouse")
