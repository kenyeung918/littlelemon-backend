from django.test import TestCase
from restaurant.models import MenuItem
from restaurant.serializers import MenuItemSerializer

class MenuViewTest(TestCase):
    def setUp(self):
        MenuItem.objects.create(
            Title="Pizza",
            Price=10,
            Inventory=20
        )

        MenuItem.objects.create(
            Title="Burger",
            Price=8,
            Inventory=15
        )

    def test_getall(self):
        items = MenuItem.objects.all()

        serialized_data = MenuItemSerializer(
            items,
            many=True
        ).data

        self.assertEqual(
            len(serialized_data),
            2
        )