from django.core.management.base import BaseCommand
from store.models import Category, Product
from decimal import Decimal


class Command(BaseCommand):
    help = 'Load sample products and categories'

    def handle(self, *args, **kwargs):
        # Create categories
        categories_data = [
            {'name': 'Electronics', 'description': 'Phones, laptops, and gadgets'},
            {'name': 'Fashion', 'description': 'Clothing and accessories'},
            {'name': 'Home & Kitchen', 'description': 'Appliances and decor'},
            {'name': 'Sports', 'description': 'Fitness and sports equipment'},
            {'name': 'Books', 'description': 'All genres of books'},
            {'name': 'Toys', 'description': 'Games and toys for all ages'},
        ]
        
        categories = {}
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            categories[cat_data['name']] = category
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created category: {category.name}'))
        
        # Create sample products
        products_data = [
            {'name': 'Wireless Headphones', 'category': 'Electronics', 'price': 79.99, 'discount': 59.99, 
             'description': 'High-quality wireless headphones with noise cancellation', 'stock': 50, 'featured': True},
            {'name': 'Smart Watch', 'category': 'Electronics', 'price': 199.99, 'discount': 149.99,
             'description': 'Fitness tracking smartwatch with heart rate monitor', 'stock': 30, 'featured': True},
            {'name': 'Laptop Backpack', 'category': 'Fashion', 'price': 49.99, 'discount': None,
             'description': 'Durable laptop backpack with USB charging port', 'stock': 100, 'featured': False},
            {'name': 'Running Shoes', 'category': 'Sports', 'price': 89.99, 'discount': 69.99,
             'description': 'Comfortable running shoes with cushioned sole', 'stock': 75, 'featured': True},
            {'name': 'Coffee Maker', 'category': 'Home & Kitchen', 'price': 129.99, 'discount': None,
             'description': 'Programmable coffee maker with thermal carafe', 'stock': 45, 'featured': False},
            {'name': 'Yoga Mat', 'category': 'Sports', 'price': 29.99, 'discount': 19.99,
             'description': 'Non-slip yoga mat with carrying strap', 'stock': 120, 'featured': True},
            {'name': 'Bluetooth Speaker', 'category': 'Electronics', 'price': 59.99, 'discount': None,
             'description': 'Portable waterproof Bluetooth speaker', 'stock': 80, 'featured': False},
            {'name': 'Cookbook Collection', 'category': 'Books', 'price': 34.99, 'discount': 24.99,
             'description': 'Set of 3 bestselling cookbooks', 'stock': 60, 'featured': True},
            {'name': 'Board Game Set', 'category': 'Toys', 'price': 44.99, 'discount': None,
             'description': 'Family board game collection for all ages', 'stock': 40, 'featured': False},
            {'name': 'Desk Lamp', 'category': 'Home & Kitchen', 'price': 39.99, 'discount': 29.99,
             'description': 'LED desk lamp with adjustable brightness', 'stock': 90, 'featured': True},
        ]
        
        for prod_data in products_data:
            category = categories[prod_data['category']]
            product, created = Product.objects.get_or_create(
                name=prod_data['name'],
                defaults={
                    'category': category,
                    'description': prod_data['description'],
                    'price': Decimal(str(prod_data['price'])),
                    'discount_price': Decimal(str(prod_data['discount'])) if prod_data['discount'] else None,
                    'stock': prod_data['stock'],
                    'featured': prod_data['featured'],
                    'available': True,
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created product: {product.name}'))
        
        self.stdout.write(self.style.SUCCESS('Sample data loaded successfully!'))
        self.stdout.write(self.style.WARNING('Note: Product images need to be added manually via admin'))
