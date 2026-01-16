from django.test import TestCase
from django.contrib.auth.models import User
from decimal import Decimal
from .models import Product, Cart, CartItem, Order, OrderItem


class ProductModelTest(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name='Test Product',
            description='Test Description',
            price=Decimal('29.99'),
            stock=10
        )

    def test_product_creation(self):
        self.assertEqual(self.product.name, 'Test Product')
        self.assertEqual(self.product.price, Decimal('29.99'))
        self.assertEqual(self.product.stock, 10)
        self.assertTrue(self.product.is_active)


class CartModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.cart = Cart.objects.create(user=self.user)
        self.product = Product.objects.create(
            name='Test Product',
            description='Test Description',
            price=Decimal('29.99'),
            stock=10
        )

    def test_cart_creation(self):
        self.assertEqual(self.cart.user, self.user)
        self.assertEqual(self.cart.total_items, 0)
        self.assertEqual(self.cart.total_price, 0)

    def test_cart_with_items(self):
        CartItem.objects.create(
            cart=self.cart,
            product=self.product,
            quantity=2
        )
        self.assertEqual(self.cart.total_items, 2)
        self.assertEqual(self.cart.total_price, Decimal('59.98'))


class OrderModelTest(TestCase):
    def setUp(self):
        self.order = Order.objects.create(
            first_name='John',
            last_name='Doe',
            email='john@example.com',
            phone='1234567890',
            address='123 Main St',
            city='New York',
            state='NY',
            zip_code='10001',
            total_amount=Decimal('99.99')
        )

    def test_order_creation(self):
        self.assertEqual(self.order.email, 'john@example.com')
        self.assertEqual(self.order.status, 'pending')
        self.assertEqual(self.order.total_amount, Decimal('99.99'))
