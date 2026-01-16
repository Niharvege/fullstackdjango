"""
Management command to load sample products into the database
Usage: python manage.py load_sample_data
"""
from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from shop.models import Product
from decimal import Decimal
import urllib.request


class Command(BaseCommand):
    help = 'Loads sample products into the database'

    def handle(self, *args, **kwargs):
        self.stdout.write('Loading sample products...')

        sample_products = [
            # Electronics
            {
                'name': 'Wireless Headphones',
                'description': 'High-quality wireless headphones with noise cancellation. Enjoy crystal clear sound and up to 30 hours of battery life.',
                'price': Decimal('79.99'),
                'stock': 25,
                'image_url': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&h=500&fit=crop',
            },
            {
                'name': 'Smart Watch',
                'description': 'Feature-packed smartwatch with fitness tracking, heart rate monitor, and GPS. Compatible with iOS and Android.',
                'price': Decimal('199.99'),
                'stock': 15,
                'image_url': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&h=500&fit=crop',
            },
            {
                'name': 'Bluetooth Speaker',
                'description': 'Portable Bluetooth speaker with 360-degree sound. Waterproof design with 12-hour battery life.',
                'price': Decimal('59.99'),
                'stock': 30,
                'image_url': 'https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=500&h=500&fit=crop',
            },
            {
                'name': 'Webcam HD',
                'description': '1080p HD webcam with built-in microphone. Perfect for video calls and streaming. Auto-focus and low-light correction.',
                'price': Decimal('69.99'),
                'stock': 35,
                'image_url': 'https://images.unsplash.com/photo-1574269909862-7e1d70bb8078?w=500&h=500&fit=crop',
            },
            {
                'name': 'Power Bank 20000mAh',
                'description': 'High-capacity power bank with dual USB ports. Fast charging support. LED battery indicator.',
                'price': Decimal('39.99'),
                'stock': 28,
                'image_url': 'https://images.unsplash.com/photo-1609091839311-d5365f9ff1c5?w=500&h=500&fit=crop',
            },
            {
                'name': 'Wireless Earbuds',
                'description': 'True wireless earbuds with premium sound quality. Touch controls and 24-hour battery life with charging case.',
                'price': Decimal('89.99'),
                'stock': 40,
                'image_url': 'https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=500&h=500&fit=crop',
            },
            {
                'name': '4K Action Camera',
                'description': 'Waterproof 4K action camera with image stabilization. Perfect for adventures and sports.',
                'price': Decimal('249.99'),
                'stock': 12,
                'image_url': 'https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=500&h=500&fit=crop',
            },
            {
                'name': 'Tablet 10-inch',
                'description': 'High-performance tablet with stunning display. Perfect for work, entertainment, and creativity.',
                'price': Decimal('299.99'),
                'stock': 18,
                'image_url': 'https://images.unsplash.com/photo-1561154464-82e9adf32764?w=500&h=500&fit=crop',
            },
            
            # Computer Accessories
            {
                'name': 'Mechanical Keyboard',
                'description': 'RGB mechanical keyboard with customizable keys. Cherry MX switches for the best typing experience.',
                'price': Decimal('129.99'),
                'stock': 20,
                'image_url': 'https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=500&h=500&fit=crop',
            },
            {
                'name': 'Ergonomic Mouse',
                'description': 'Wireless ergonomic mouse designed for comfort. Reduces wrist strain with adjustable DPI settings.',
                'price': Decimal('29.99'),
                'stock': 45,
                'image_url': 'https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=500&h=500&fit=crop',
            },
            {
                'name': 'USB-C Hub',
                'description': '7-in-1 USB-C hub with HDMI, USB 3.0 ports, SD card reader, and power delivery. Perfect for laptops and tablets.',
                'price': Decimal('34.99'),
                'stock': 50,
                'image_url': 'https://images.unsplash.com/photo-1625948515291-69613efd103f?w=500&h=500&fit=crop',
            },
            {
                'name': 'Monitor Stand',
                'description': 'Adjustable monitor stand with built-in USB hub. Ergonomic design for comfortable viewing.',
                'price': Decimal('44.99'),
                'stock': 30,
                'image_url': 'https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=500&h=500&fit=crop',
            },
            {
                'name': 'Laptop Cooling Pad',
                'description': 'Laptop cooling pad with 5 quiet fans. Adjustable height and dual USB ports.',
                'price': Decimal('24.99'),
                'stock': 35,
                'image_url': 'https://images.unsplash.com/photo-1593640408182-31c70c8268f5?w=500&h=500&fit=crop',
            },
            
            # Accessories
            {
                'name': 'Laptop Backpack',
                'description': 'Durable laptop backpack with multiple compartments. Fits laptops up to 15.6 inches. Water-resistant material.',
                'price': Decimal('49.99'),
                'stock': 40,
                'image_url': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=500&h=500&fit=crop',
            },
            {
                'name': 'Phone Stand',
                'description': 'Adjustable phone stand for desk. Compatible with all smartphones. Sturdy aluminum construction.',
                'price': Decimal('19.99'),
                'stock': 60,
                'image_url': 'https://images.unsplash.com/photo-1601784551446-20c9e07cdbdb?w=500&h=500&fit=crop',
            },
            {
                'name': 'Cable Organizer Set',
                'description': 'Complete cable management solution. Includes clips, sleeves, and ties to keep your workspace tidy.',
                'price': Decimal('14.99'),
                'stock': 75,
                'image_url': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=500&h=500&fit=crop',
            },
            {
                'name': 'Desk Lamp LED',
                'description': 'Modern LED desk lamp with touch control. Adjustable brightness and color temperature.',
                'price': Decimal('35.99'),
                'stock': 28,
                'image_url': 'https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=500&h=500&fit=crop',
            },
            {
                'name': 'Wireless Charger',
                'description': 'Fast wireless charging pad compatible with all Qi-enabled devices. LED indicator and non-slip surface.',
                'price': Decimal('24.99'),
                'stock': 50,
                'image_url': 'https://images.unsplash.com/photo-1591290619762-9f0a4be4c12e?w=500&h=500&fit=crop',
            },
            
            # Gaming
            {
                'name': 'Gaming Mouse',
                'description': 'Professional gaming mouse with 16000 DPI, RGB lighting, and programmable buttons.',
                'price': Decimal('54.99'),
                'stock': 25,
                'image_url': 'https://images.unsplash.com/photo-1563297007-0686b7003af7?w=500&h=500&fit=crop',
            },
            {
                'name': 'Gaming Headset',
                'description': 'Surround sound gaming headset with noise-canceling microphone. Compatible with PC, PS5, and Xbox.',
                'price': Decimal('79.99'),
                'stock': 22,
                'image_url': 'https://images.unsplash.com/photo-1599669454699-248893623440?w=500&h=500&fit=crop',
            },
            {
                'name': 'Mechanical Gaming Keyboard RGB',
                'description': 'Full RGB mechanical gaming keyboard with macro keys and anti-ghosting technology.',
                'price': Decimal('119.99'),
                'stock': 15,
                'image_url': 'https://images.unsplash.com/photo-1595225476474-87563907a212?w=500&h=500&fit=crop',
            },
            {
                'name': 'Gaming Chair',
                'description': 'Ergonomic gaming chair with lumbar support, adjustable armrests, and 360-degree swivel.',
                'price': Decimal('199.99'),
                'stock': 10,
                'image_url': 'https://images.unsplash.com/photo-1598550476439-6847785fcea6?w=500&h=500&fit=crop',
            },
            
            # Audio
            {
                'name': 'Studio Microphone',
                'description': 'Professional USB microphone for streaming, podcasting, and recording. Plug-and-play with cardioid pattern.',
                'price': Decimal('89.99'),
                'stock': 20,
                'image_url': 'https://images.unsplash.com/photo-1590602847861-f357a9332bbc?w=500&h=500&fit=crop',
            },
            {
                'name': 'Soundbar',
                'description': '2.1 channel soundbar with wireless subwoofer. Enhance your TV audio experience.',
                'price': Decimal('149.99'),
                'stock': 14,
                'image_url': 'https://images.unsplash.com/photo-1545454675-3531b543be5d?w=500&h=500&fit=crop',
            },
            {
                'name': 'Portable Radio',
                'description': 'Vintage-style portable Bluetooth radio with FM/AM tuner and aux input.',
                'price': Decimal('39.99'),
                'stock': 25,
                'image_url': 'https://images.unsplash.com/photo-1524678606370-a47ad25cb82a?w=500&h=500&fit=crop',
            },
        ]

        created_count = 0
        for product_data in sample_products:
            image_url = product_data.pop('image_url', None)
            product, created = Product.objects.get_or_create(
                name=product_data['name'],
                defaults=product_data
            )
            
            if created and image_url:
                try:
                    # Download and save the image
                    image_name = f"{product.name.lower().replace(' ', '_')}.jpg"
                    with urllib.request.urlopen(image_url) as response:
                        image_content = response.read()
                        product.image.save(image_name, ContentFile(image_content), save=True)
                    self.stdout.write(
                        self.style.SUCCESS(f'Created: {product.name} (with image)')
                    )
                    created_count += 1
                except Exception as e:
                    self.stdout.write(
                        self.style.WARNING(f'Created: {product.name} (image download failed: {str(e)})')
                    )
                    created_count += 1
            elif created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Created: {product.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Already exists: {product.name}')
                )

        self.stdout.write(
            self.style.SUCCESS(
                f'\nSuccessfully loaded {created_count} new products!'
            )
        )
