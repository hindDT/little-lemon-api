from django.test import TestCase
from .models import MenuItem

class MenuItemTest(TestCase):
    def test_create_menu_item(self):
        item = MenuItem.objects.create(title="Pizza", price=12.99, inventory=10)
        self.assertEqual(item.title, "Pizza")
