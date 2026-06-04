"""
api/tests.py
Full test suite for the ShopHub REST API.

Run with:
    python manage.py test api
"""
from decimal import Decimal
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken

from store.models import Category, Product
from orders.models import Order, OrderItem


# ─── Helpers ──────────────────────────────────────────────────────────────────

def make_user(username='testuser', password='TestPass123!', is_staff=False):
    user = User.objects.create_user(
        username=username,
        email=f'{username}@test.com',
        password=password,
        first_name='Test',
        last_name='User',
        is_staff=is_staff,
    )
    return user


def auth_client(user):
    client = APIClient()
    refresh = RefreshToken.for_user(user)
    client.credentials(HTTP_AUTHORIZATION=f'Bearer {str(refresh.access_token)}')
    return client


def make_category(name='Electronics'):
    return Category.objects.create(name=name, slug=name.lower(), description='Test category')


def make_product(category, name='Headphones', price='99.99', stock=50, featured=False):
    return Product.objects.create(
        category=category,
        name=name,
        slug=name.lower().replace(' ', '-'),
        description='Test product description',
        price=Decimal(price),
        stock=stock,
        available=True,
        featured=featured,
    )


# ═════════════════════════════════════════════════════════════════════════════
# AUTH TESTS
# ═════════════════════════════════════════════════════════════════════════════

class AuthRegisterTests(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.url = reverse('api:auth-register')

    def test_register_success(self):
        payload = {
            'username': 'newuser',
            'email': 'newuser@test.com',
            'first_name': 'New',
            'last_name': 'User',
            'password': 'StrongPass123!',
            'password2': 'StrongPass123!',
        }
        res = self.client.post(self.url, payload, format='json')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        self.assertIn('tokens', res.data)
        self.assertIn('access', res.data['tokens'])
        self.assertIn('refresh', res.data['tokens'])
        self.assertEqual(res.data['user']['username'], 'newuser')

    def test_register_password_mismatch(self):
        payload = {
            'username': 'user2',
            'email': 'user2@test.com',
            'password': 'StrongPass123!',
            'password2': 'WrongPass123!',
        }
        res = self.client.post(self.url, payload, format='json')
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)

    def test_register_duplicate_email(self):
        make_user(username='existing', password='Pass123!')
        User.objects.filter(username='existing').update(email='dup@test.com')
        payload = {
            'username': 'another',
            'email': 'dup@test.com',
            'password': 'StrongPass123!',
            'password2': 'StrongPass123!',
        }
        res = self.client.post(self.url, payload, format='json')
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)

    def test_register_duplicate_username(self):
        make_user('dupeuser')
        payload = {
            'username': 'dupeuser',
            'email': 'unique@test.com',
            'password': 'StrongPass123!',
            'password2': 'StrongPass123!',
        }
        res = self.client.post(self.url, payload, format='json')
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)


class AuthLoginTests(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.user = make_user()
        self.url = reverse('api:auth-login')

    def test_login_success(self):
        res = self.client.post(self.url, {'username': 'testuser', 'password': 'TestPass123!'})
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertIn('access', res.data)
        self.assertIn('refresh', res.data)

    def test_login_wrong_password(self):
        res = self.client.post(self.url, {'username': 'testuser', 'password': 'wrongpass'})
        self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)


class AuthProfileTests(TestCase):

    def setUp(self):
        self.user   = make_user()
        self.client = auth_client(self.user)
        self.url    = reverse('api:auth-profile')

    def test_get_profile(self):
        res = self.client.get(self.url)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['username'], 'testuser')

    def test_update_profile(self):
        res = self.client.patch(self.url, {'first_name': 'Updated'}, format='json')
        self.assertEqual(res.status_code, status.HTTP_200_OK)

    def test_profile_unauthenticated(self):
        res = APIClient().get(self.url)
        self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)


class AuthLogoutTests(TestCase):

    def setUp(self):
        self.user = make_user()
        self.url  = reverse('api:auth-logout')

    def test_logout_success(self):
        refresh = RefreshToken.for_user(self.user)
        client  = auth_client(self.user)
        res = client.post(self.url, {'refresh': str(refresh)}, format='json')
        self.assertEqual(res.status_code, status.HTTP_200_OK)

    def test_logout_invalid_token(self):
        client = auth_client(self.user)
        res = client.post(self.url, {'refresh': 'badtoken'}, format='json')
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)


# ═════════════════════════════════════════════════════════════════════════════
# CATEGORY TESTS
# ═════════════════════════════════════════════════════════════════════════════

class CategoryTests(TestCase):

    def setUp(self):
        self.admin   = make_user('admin', is_staff=True)
        self.user    = make_user('user')
        self.category = make_category('Electronics')
        self.list_url = reverse('api:category-list')
        self.detail_url = reverse('api:category-detail', kwargs={'slug': 'electronics'})

    # READ
    def test_list_categories_public(self):
        res = APIClient().get(self.list_url)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(res.data['results']), 1)

    def test_category_detail_public(self):
        res = APIClient().get(self.detail_url)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['name'], 'Electronics')

    # CREATE
    def test_create_category_as_admin(self):
        client = auth_client(self.admin)
        res = client.post(self.list_url, {'name': 'Books', 'slug': 'books'}, format='json')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)

    def test_create_category_as_regular_user_forbidden(self):
        client = auth_client(self.user)
        res = client.post(self.list_url, {'name': 'Books', 'slug': 'books'}, format='json')
        self.assertEqual(res.status_code, status.HTTP_403_FORBIDDEN)

    # UPDATE
    def test_update_category_as_admin(self):
        client = auth_client(self.admin)
        res = client.patch(self.detail_url, {'description': 'Updated'}, format='json')
        self.assertEqual(res.status_code, status.HTTP_200_OK)

    # DELETE
    def test_delete_category_as_admin(self):
        cat = make_category('Toys')
        url = reverse('api:category-detail', kwargs={'slug': cat.slug})
        client = auth_client(self.admin)
        res = client.delete(url)
        self.assertEqual(res.status_code, status.HTTP_204_NO_CONTENT)


# ═════════════════════════════════════════════════════════════════════════════
# PRODUCT TESTS
# ═════════════════════════════════════════════════════════════════════════════

class ProductTests(TestCase):

    def setUp(self):
        self.admin    = make_user('admin', is_staff=True)
        self.user     = make_user('user')
        self.category = make_category()
        self.product  = make_product(self.category, name='Wireless Mouse')
        self.list_url   = reverse('api:product-list')
        self.detail_url = reverse('api:product-detail', kwargs={'slug': self.product.slug})

    # READ
    def test_list_products_public(self):
        res = APIClient().get(self.list_url)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(res.data['count'], 1)

    def test_search_products(self):
        res = APIClient().get(self.list_url, {'q': 'Mouse'})
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['count'], 1)

    def test_search_no_match(self):
        res = APIClient().get(self.list_url, {'q': 'ZZZnonexistent'})
        self.assertEqual(res.data['count'], 0)

    def test_filter_by_category(self):
        res = APIClient().get(self.list_url, {'category': self.category.slug})
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['count'], 1)

    def test_filter_by_price_range(self):
        res = APIClient().get(self.list_url, {'min_price': '50', 'max_price': '200'})
        self.assertEqual(res.status_code, status.HTTP_200_OK)

    def test_product_detail_public(self):
        res = APIClient().get(self.detail_url)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['name'], 'Wireless Mouse')

    # CREATE
    def test_create_product_as_admin(self):
        client = auth_client(self.admin)
        payload = {
            'category_id': self.category.id,
            'name': 'Keyboard',
            'description': 'Mechanical keyboard',
            'price': '149.99',
            'stock': 20,
        }
        res = client.post(self.list_url, payload, format='json')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)

    def test_create_product_as_user_forbidden(self):
        client  = auth_client(self.user)
        payload = {'name': 'X', 'category_id': self.category.id, 'price': '10.00', 'stock': 5}
        res = client.post(self.list_url, payload, format='json')
        self.assertEqual(res.status_code, status.HTTP_403_FORBIDDEN)

    # UPDATE
    def test_update_product_price_admin(self):
        client = auth_client(self.admin)
        res = client.patch(self.detail_url, {'price': '79.99'}, format='json')
        self.assertEqual(res.status_code, status.HTTP_200_OK)

    # DELETE
    def test_delete_product_admin(self):
        p   = make_product(self.category, name='Delete Me')
        url = reverse('api:product-detail', kwargs={'slug': p.slug})
        client = auth_client(self.admin)
        res = client.delete(url)
        self.assertEqual(res.status_code, status.HTTP_204_NO_CONTENT)


# ═════════════════════════════════════════════════════════════════════════════
# CART TESTS
# ═════════════════════════════════════════════════════════════════════════════

class CartTests(TestCase):

    def setUp(self):
        self.client   = APIClient()
        self.category = make_category()
        self.product  = make_product(self.category, name='Laptop', price='999.99', stock=10)

    def test_cart_empty_on_start(self):
        res = self.client.get(reverse('api:cart-detail'))
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['total_items'], 0)

    def test_add_to_cart(self):
        res = self.client.post(reverse('api:cart-add'), {
            'product_id': self.product.id,
            'quantity': 2,
        }, format='json')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['cart']['total_items'], 2)

    def test_add_exceeds_stock(self):
        res = self.client.post(reverse('api:cart-add'), {
            'product_id': self.product.id,
            'quantity': 100,
        }, format='json')
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)

    def test_update_cart_quantity(self):
        self.client.post(reverse('api:cart-add'), {'product_id': self.product.id, 'quantity': 2}, format='json')
        res = self.client.patch(
            reverse('api:cart-update', kwargs={'product_id': self.product.id}),
            {'quantity': 5},
            format='json',
        )
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['cart']['total_items'], 5)

    def test_update_quantity_zero_removes_item(self):
        self.client.post(reverse('api:cart-add'), {'product_id': self.product.id, 'quantity': 1}, format='json')
        res = self.client.patch(
            reverse('api:cart-update', kwargs={'product_id': self.product.id}),
            {'quantity': 0},
            format='json',
        )
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['cart']['total_items'], 0)

    def test_remove_from_cart(self):
        self.client.post(reverse('api:cart-add'), {'product_id': self.product.id, 'quantity': 3}, format='json')
        res = self.client.delete(
            reverse('api:cart-remove', kwargs={'product_id': self.product.id})
        )
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['cart']['total_items'], 0)

    def test_clear_cart(self):
        self.client.post(reverse('api:cart-add'), {'product_id': self.product.id, 'quantity': 3}, format='json')
        res = self.client.delete(reverse('api:cart-clear'))
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['cart']['total_items'], 0)


# ═════════════════════════════════════════════════════════════════════════════
# ORDER TESTS
# ═════════════════════════════════════════════════════════════════════════════

SHIPPING = {
    'first_name': 'John',
    'last_name':  'Doe',
    'email':      'john@test.com',
    'phone':      '5550001',
    'address':    '123 Main St',
    'city':       'New York',
    'state':      'NY',
    'zip_code':   '10001',
    'country':    'USA',
}


class OrderCheckoutTests(TestCase):

    def setUp(self):
        self.user     = make_user()
        self.category = make_category()
        self.product  = make_product(self.category, name='Headset', price='59.99', stock=20)

    def _add_to_cart(self, client):
        client.post(reverse('api:cart-add'), {'product_id': self.product.id, 'quantity': 2}, format='json')

    def test_checkout_requires_login(self):
        res = APIClient().post(reverse('api:order-checkout'), SHIPPING, format='json')
        self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_checkout_empty_cart(self):
        client = auth_client(self.user)
        res = client.post(reverse('api:order-checkout'), SHIPPING, format='json')
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('empty', res.data['error'].lower())

    def test_checkout_success(self):
        client = auth_client(self.user)
        self._add_to_cart(client)
        res = client.post(reverse('api:order-checkout'), SHIPPING, format='json')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        self.assertIn('order_number', res.data)
        self.assertIn('total_amount', res.data)

    def test_checkout_creates_order_items(self):
        client = auth_client(self.user)
        self._add_to_cart(client)
        res = client.post(reverse('api:order-checkout'), SHIPPING, format='json')
        order = Order.objects.get(order_number=res.data['order_number'])
        self.assertEqual(order.items.count(), 1)
        self.assertEqual(order.items.first().quantity, 2)

    def test_order_invalid_shipping(self):
        client = auth_client(self.user)
        self._add_to_cart(client)
        bad = SHIPPING.copy()
        bad['email'] = 'not-an-email'
        res = client.post(reverse('api:order-checkout'), bad, format='json')
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)


class OrderListDetailTests(TestCase):

    def setUp(self):
        self.user    = make_user()
        self.other   = make_user('other')
        self.admin   = make_user('admin', is_staff=True)
        self.category = make_category()
        self.product  = make_product(self.category, price='10.00', stock=10)

        # Create an order for self.user
        self.order = Order.objects.create(
            user=self.user,
            order_number='TEST000001',
            first_name='John', last_name='Doe',
            email='john@test.com', phone='555',
            address='123 St', city='NY', state='NY',
            zip_code='10001', country='USA',
            total_amount=Decimal('10.00'),
        )
        OrderItem.objects.create(
            order=self.order, product=self.product,
            price=Decimal('10.00'), quantity=1,
        )

    def test_user_can_list_own_orders(self):
        client = auth_client(self.user)
        res = client.get(reverse('api:order-list'))
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['count'], 1)

    def test_other_user_sees_empty_list(self):
        client = auth_client(self.other)
        res = client.get(reverse('api:order-list'))
        self.assertEqual(res.data['count'], 0)

    def test_user_can_view_own_order_detail(self):
        client = auth_client(self.user)
        res = client.get(reverse('api:order-detail', kwargs={'order_number': 'TEST000001'}))
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['order_number'], 'TEST000001')

    def test_other_user_cannot_view_order(self):
        client = auth_client(self.other)
        res = client.get(reverse('api:order-detail', kwargs={'order_number': 'TEST000001'}))
        self.assertEqual(res.status_code, status.HTTP_403_FORBIDDEN)

    def test_admin_can_list_all_orders(self):
        client = auth_client(self.admin)
        res = client.get(reverse('api:admin-order-list'))
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(res.data['count'], 1)

    def test_admin_can_update_order_status(self):
        client = auth_client(self.admin)
        res = client.patch(
            reverse('api:admin-order-update', kwargs={'pk': self.order.pk}),
            {'status': 'shipped'},
            format='json',
        )
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.order.refresh_from_db()
        self.assertEqual(self.order.status, 'shipped')

    def test_non_admin_cannot_access_admin_orders(self):
        client = auth_client(self.user)
        res = client.get(reverse('api:admin-order-list'))
        self.assertEqual(res.status_code, status.HTTP_403_FORBIDDEN)
