from django.test import TestCase
from django.urls import reverse

from apps.catalog.models import Category, Product


class HomeViewTest(TestCase):
    def test_home_returns_200(self):
        response = self.client.get(reverse("catalog:home"))
        self.assertEqual(response.status_code, 200)

    def test_home_uses_correct_template(self):
        response = self.client.get(reverse("catalog:home"))
        self.assertTemplateUsed(response, "catalog/home.html")


class ProductListViewTest(TestCase):
    def setUp(self):
        self.cat = Category.objects.create(name="Tech", slug="tech")
        Product.objects.create(
            name="Mouse", slug="mouse", price="50.00",
            stock=10, active=True, category=self.cat,
        )

    def test_list_returns_200(self):
        response = self.client.get(reverse("catalog:product_list"))
        self.assertEqual(response.status_code, 200)

    def test_filter_by_category(self):
        response = self.client.get(
            reverse("catalog:product_list") + "?categoria=tech"
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Mouse")

    def test_invalid_category_returns_404(self):
        response = self.client.get(
            reverse("catalog:product_list") + "?categoria=nao-existe"
        )
        self.assertEqual(response.status_code, 404)


class ProductDetailViewTest(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name="Teclado", slug="teclado", price="150.00", stock=3, active=True
        )

    def test_detail_returns_200(self):
        response = self.client.get(
            reverse("catalog:product_detail", kwargs={"slug": "teclado"})
        )
        self.assertEqual(response.status_code, 200)

    def test_invalid_slug_returns_404(self):
        response = self.client.get(
            reverse("catalog:product_detail", kwargs={"slug": "nao-existe"})
        )
        self.assertEqual(response.status_code, 404)
