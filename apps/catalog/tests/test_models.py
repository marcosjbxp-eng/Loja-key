from django.test import TestCase

from apps.catalog.models import Category, Product


class CategoryModelTest(TestCase):
    def test_str(self):
        cat = Category(name="Eletrônicos", slug="eletronicos")
        self.assertEqual(str(cat), "Eletrônicos")


class ProductModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Test", slug="test")

    def test_in_stock_true(self):
        p = Product(name="P", slug="p", price="10.00", stock=5)
        self.assertTrue(p.in_stock)

    def test_in_stock_false(self):
        p = Product(name="P", slug="p", price="10.00", stock=0)
        self.assertFalse(p.in_stock)

    def test_str(self):
        p = Product(name="Teclado", slug="teclado", price="99.00")
        self.assertEqual(str(p), "Teclado")
