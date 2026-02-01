from django.core.management.base import BaseCommand
from apps.catalog.models import Category, Collection, Product
import random
from decimal import Decimal

class Command(BaseCommand):
    help = 'Populates the database with synthetic data for eyewear'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING('Cleaning up existing data...'))
        Product.objects.all().delete()
        Category.objects.all().delete()
        Collection.objects.all().delete()

        self.stdout.write(self.style.SUCCESS('Creating Categories...'))
        sunglasses_cat, _ = Category.objects.get_or_create(name='Sunglasses')
        glasses_cat, _ = Category.objects.get_or_create(name='Glasses')

        self.stdout.write(self.style.SUCCESS('Creating Collections...'))
        collections_data = ['2026 Collection', 'Bold Collection', 'Pocket Collection', 'Fall Collection']
        collections = {}
        for col_name in collections_data:
            col, _ = Collection.objects.get_or_create(name=col_name)
            collections[col_name] = col

        self.stdout.write(self.style.SUCCESS('Creating Specific Products...'))
        specific_products = [
            {
                'name': 'Bouquet 02',
                'price': Decimal('270.00'),
                'category': sunglasses_cat,
                'collection': collections['2026 Collection'],
                'lens_width': Decimal('55.4'), 'bridge_width': Decimal('20.0'),
                'frame_front': Decimal('145.5'), 'temple_length': Decimal('129.8'),
                'lens_height': Decimal('30.0'),
                'details': {
                    'frame_material': 'Silver Metal', 'lens_color': 'Clear',
                    'shape': 'Cat-eye', 'uv_protection': '99.9% of UV Rays'
                }
            },
            {
                'name': 'Gamot 02',
                'price': Decimal('215.00'),
                'category': glasses_cat,
                'collection': collections['Bold Collection'],
                'lens_width': Decimal('54.0'), 'bridge_width': Decimal('19.0'),
                'frame_front': Decimal('142.0'), 'temple_length': Decimal('148.0'),
                'lens_height': Decimal('35.0'),
                'details': {
                    'frame_material': 'Titanium', 'lens_color': 'Blue Light Filter',
                    'shape': 'Rectangular', 'uv_protection': '100%'
                }
            },
            {
                'name': 'Musubi 02',
                'price': Decimal('215.00'),
                'category': glasses_cat,
                'collection': collections['Pocket Collection'],
                'lens_width': Decimal('52.5'), 'bridge_width': Decimal('21.0'),
                'frame_front': Decimal('140.0'), 'temple_length': Decimal('145.0'),
                'lens_height': Decimal('38.0'),
                'details': {
                    'frame_material': 'Acetate', 'lens_color': 'Clear',
                    'shape': 'Oval', 'uv_protection': 'UV400'
                }
            },
            {
                'name': 'Origami 031',
                'price': Decimal('215.00'),
                'category': glasses_cat,
                'collection': collections['Fall Collection'],
                'lens_width': Decimal('56.0'), 'bridge_width': Decimal('18.0'),
                'frame_front': Decimal('144.0'), 'temple_length': Decimal('150.0'),
                'lens_height': Decimal('40.0'),
                'details': {
                    'frame_material': 'Gold Metal', 'lens_color': 'Clear',
                    'shape': 'Round', 'uv_protection': '99.9%'
                }
            }
        ]

        for p_data in specific_products:
            details = p_data.pop('details')
            product = Product.objects.create(
                **p_data,
                description=f"High-quality {p_data['name']} from {p_data['collection'].name}.",
                frame_material=details.get('frame_material', ''),
                lens_color=details.get('lens_color', ''),
                shape=details.get('shape', ''),
                uv_protection=details.get('uv_protection', ''),
                manufacturer='IICOMBINED CO., LTD.',
                country_of_origin='China'
            )
            self.stdout.write(f"Created {product.name}")

        self.stdout.write(self.style.SUCCESS('Creating Synthetic Products...'))
        adjectives = ['Black', 'Crystal', 'Tortoise', 'Matte', 'Glossy', 'Vintage', 'Modern']
        nouns = ['Vision', 'Sight', 'View', 'Look', 'See', 'Focus', 'Frame']
        
        for i in range(10):
            name = f"{random.choice(adjectives)} {random.choice(nouns)} {random.randint(10, 99)}"
            category = random.choice([sunglasses_cat, glasses_cat])
            collection = random.choice(list(collections.values()))
            
            Product.objects.create(
                name=name,
                price=Decimal(random.randint(150, 350)),
                category=category,
                collection=collection,
                description=f"Synthetic product {name}.",
                lens_width=Decimal(random.randint(480, 600)) / 10,
                bridge_width=Decimal(random.randint(150, 250)) / 10,
                frame_front=Decimal(random.randint(1350, 1500)) / 10,
                temple_length=Decimal(random.randint(1300, 1500)) / 10,
                lens_height=Decimal(random.randint(300, 450)) / 10,
                frame_material=random.choice(['Acetate', 'Metal', 'Titanium']),
                lens_color=random.choice(['Black', 'Brown', 'Green', 'Clear']),
                shape=random.choice(['Square', 'Round', 'Cat-eye', 'Aviator']),
                uv_protection='99.9%',
                manufacturer='IICOMBINED CO., LTD.',
                country_of_origin=random.choice(['China', 'South Korea', 'Italy'])
            )

        self.stdout.write(self.style.SUCCESS('Database populated successfully!'))
