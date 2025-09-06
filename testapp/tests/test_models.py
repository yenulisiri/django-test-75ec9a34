from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculation = Calculation.objects.create(
            input1=5,
            input2=3,
            operation='add'
        )
        self.assertEqual(calculation.input1, 5)
        self.assertEqual(calculation.input2, 3)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 8)

    def test_model_validation(self):
        calculation = Calculation(input1=5, input2=0, operation='divide')
        with self.assertRaises(ValueError) as context:
            calculation.save()
        self.assertEqual(str(context.exception), "Division by zero is not allowed.")
        self.assertIsNone(calculation.result)
        self.assertEqual(calculation.error, "Division by zero is not allowed.")

    def test_model_methods(self):
        calculation = Calculation.objects.create(
            input1=10,
            input2=2,
            operation='divide'
        )
        self.assertEqual(str(calculation), "10.0000000000 divide 2.0000000000 = 5.0000000000")

        calculation = Calculation.objects.create(
            input1=5,
            input2=3,
            operation='add'
        )
        self.assertEqual(str(calculation), "5.0000000000 add 3.0000000000 = 8.0000000000")