from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Category, Product


class ProductAccessTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='tester',
            email='tester@example.com',
            password='StrongPass123!',
        )
        category = Category.objects.create(name='Техника')
        self.product = Product.objects.create(
            name='Товар',
            description='Описание',
            category=category,
            price='100.00',
        )

    def test_home_is_public(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_detail_requires_login(self):
        response = self.client.get(
            reverse('product_detail', args=[self.product.pk])
        )
        self.assertEqual(response.status_code, 302)

    def test_authenticated_user_can_open_detail(self):
        self.client.force_login(self.user)
        response = self.client.get(
            reverse('product_detail', args=[self.product.pk])
        )
        self.assertEqual(response.status_code, 200)