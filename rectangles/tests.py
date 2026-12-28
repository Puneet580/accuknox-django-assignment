from django.test import SimpleTestCase

from .rectangle import Rectangle


class RectangleTests(SimpleTestCase):
    def test_order_and_repeat_iteration(self):
        rectangle = Rectangle(10, 5)
        for _ in range(2):
            self.assertEqual(list(rectangle), [{"length": 10}, {"width": 5}])

    def test_required_dimensions(self):
        with self.assertRaises(TypeError):
            Rectangle(10)

    def test_invalid_types(self):
        for args in [(True, 4), ("10", 5), (10, 5.0)]:
            with self.subTest(args=args), self.assertRaises(TypeError):
                Rectangle(*args)
