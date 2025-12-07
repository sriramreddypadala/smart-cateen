from django.core.management.base import BaseCommand
from canteen.models import Item, ComboOffer


class Command(BaseCommand):
    help = 'Seed initial menu items and combos'

    def handle(self, *args, **options):
        # Create menu items
        items_data = [
            {
                'name': 'Biryani',
                'description': 'Fragrant basmati rice cooked with spices and meat',
                'price': 100.00,
                'is_veg': False,
                'is_fast_prep': False,
                'stock_quantity': 20,
                'in_stock': True,
            },
            {
                'name': 'Fried Rice',
                'description': 'Delicious fried rice with vegetables',
                'price': 60.00,
                'is_veg': True,
                'is_fast_prep': True,
                'stock_quantity': 30,
                'in_stock': True,
            },
            {
                'name': 'Cold Drink',
                'description': 'Refreshing cold beverage',
                'price': 20.00,
                'is_veg': True,
                'is_fast_prep': True,
                'stock_quantity': 50,
                'in_stock': True,
            },
            {
                'name': 'Burger',
                'description': 'Delicious burger with fresh ingredients',
                'price': 70.00,
                'is_veg': True,
                'is_fast_prep': True,
                'stock_quantity': 25,
                'in_stock': True,
            },
            {
                'name': 'Pizza',
                'description': 'Cheesy pizza with toppings',
                'price': 80.00,
                'is_veg': True,
                'is_fast_prep': False,
                'stock_quantity': 15,
                'in_stock': True,
            },
            {
                'name': 'Water Bottle',
                'description': 'Pure drinking water',
                'price': 20.00,
                'is_veg': True,
                'is_fast_prep': True,
                'stock_quantity': 100,
                'in_stock': True,
            },
            {
                'name': 'Paneer Tikka',
                'description': 'Grilled paneer with spices',
                'price': 90.00,
                'is_veg': True,
                'is_fast_prep': False,
                'stock_quantity': 18,
                'in_stock': True,
            },
            {
                'name': 'Chicken Tikka',
                'description': 'Grilled chicken with spices',
                'price': 110.00,
                'is_veg': False,
                'is_fast_prep': False,
                'stock_quantity': 22,
                'in_stock': True,
            },
            {
                'name': 'Samosa',
                'description': 'Crispy fried pastry with filling',
                'price': 15.00,
                'is_veg': True,
                'is_fast_prep': True,
                'stock_quantity': 40,
                'in_stock': True,
            },
            {
                'name': 'Chai',
                'description': 'Hot Indian tea',
                'price': 10.00,
                'is_veg': True,
                'is_fast_prep': True,
                'stock_quantity': 60,
                'in_stock': True,
            },
        ]

        created_items = []
        for item_data in items_data:
            item, created = Item.objects.get_or_create(
                name=item_data['name'],
                defaults=item_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created item: {item.name}'))
                created_items.append(item)
            else:
                self.stdout.write(f'Item already exists: {item.name}')

        # Create combos
        if created_items or Item.objects.exists():
            fried_rice = Item.objects.filter(name='Fried Rice').first()
            cold_drink = Item.objects.filter(name='Cold Drink').first()
            burger = Item.objects.filter(name='Burger').first()
            samosa = Item.objects.filter(name='Samosa').first()

            if fried_rice and cold_drink:
                combo1, created = ComboOffer.objects.get_or_create(
                    name='Fried Rice + Drink Combo',
                    defaults={
                        'description': 'Fried Rice with Cold Drink - Save ₹5',
                        'combo_price': 75.00,
                        'is_active': True,
                    }
                )
                if created:
                    combo1.items.add(fried_rice, cold_drink)
                    self.stdout.write(self.style.SUCCESS(f'Created combo: {combo1.name}'))
                else:
                    self.stdout.write(f'Combo already exists: {combo1.name}')

            if burger and samosa and cold_drink:
                combo2, created = ComboOffer.objects.get_or_create(
                    name='Burger + Samosa + Drink',
                    defaults={
                        'description': 'Burger with Samosa and Cold Drink - Save ₹10',
                        'combo_price': 95.00,
                        'is_active': True,
                    }
                )
                if created:
                    combo2.items.add(burger, samosa, cold_drink)
                    self.stdout.write(self.style.SUCCESS(f'Created combo: {combo2.name}'))
                else:
                    self.stdout.write(f'Combo already exists: {combo2.name}')

        self.stdout.write(self.style.SUCCESS('Data seeding completed!'))
