from django.test import TestCase

from api.models import Product


class ProductListViewTest(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name="Laptop",
            category="electronics",
            price=5000,
            sku="lpt-001",
            is_active=True,
        )

    def test_product_list_view(self):
        url = "/api/products/"
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Laptop")


class ProductListDetailViewTest(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name="Laptop",
            category="electronics",
            price=5000,
            sku="lpt-001",
            is_active=True,
        )

    def test_product_detail_view(self):
        url = f"/api/products/{self.product.id}/"
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Laptop")
        self.assertContains(response, "electronics")

    def test_product_detail_view_returns_404_if_not_found(self):
        url = f"/api/products/{self.product.id + 1}/"
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)


class ProductCreateViewTest(TestCase):
    def test_create_product(self):
        url = "/api/products/"
        payload = {
            "name": "Keyboard",
            "category": "accessories",
            "price": "199.90",
            "sku": "kbd-001",
            "is_active": True,
        }

        response = self.client.post(url, payload, content_type="application/json")

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Product.objects.count(), 1)

        product = Product.objects.first()
        self.assertEqual(product.name, "Keyboard")
        self.assertEqual(product.category, "accessories")
        self.assertEqual(str(product.price), "199.90")
        self.assertTrue(product.is_active)


class ProductUpdateViewTest(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name="Laptop",
            category="electronics",
            price=5000,
            sku="lpt-001",
            is_active=True,
        )

    def test_update_product(self):
        url = f"/api/products/{self.product.id}/"
        payload = {
            "price": "399.90",
        }

        response = self.client.put(url, payload, content_type="application/json")
        self.assertEqual(response.status_code, 200)

        self.product.refresh_from_db()
        self.assertEqual(str(self.product.price), "399.90")


class ProductDeleteViewTest(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name="Delete Me",
            category="misc",
            price=10,
            sku="del-001",
            is_active=True,
        )

    def test_delete_product(self):
        url = f"/api/products/{self.product.id}/"
        response = self.client.delete(url)

        self.assertEqual(response.status_code, 204)
        self.assertEqual(Product.objects.count(), 0)

class ProductViewMethodNotAllowedTest(TestCase):
    def test_list_view_returns_405_for_method_not_allowed(self):
        url = f"/api/products/"
        response = self.client.put(url)
        self.assertEqual(response.status_code, 405)
    
    def test_detail_view_returns_405_for_method_not_allowed(self):
        url = f"/api/products/1/"
        response = self.client.post(url)
        self.assertEqual(response.status_code, 405)