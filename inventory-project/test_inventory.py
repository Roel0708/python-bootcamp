import unittest

from inventory import (
    Product,
    is_bijna_op,
    totaal_aantal,
    maak_product,
)


class TestInventory(unittest.TestCase):
    def test_is_bijna_op(self):
        self.assertEqual(is_bijna_op(-1), False)
        self.assertEqual(is_bijna_op(0), False)
        self.assertEqual(is_bijna_op(1), True)
        self.assertEqual(is_bijna_op(3), True)
        self.assertEqual(is_bijna_op(4), True)
        self.assertEqual(is_bijna_op(5), False)

    def test_totaal_aantal(self):
        producten = [
            Product("Appels", 5, 0.75),
            Product("peren", 3, 0.60),
        ]
        self.assertEqual(totaal_aantal(producten), 8)

    def test_voeg_voorraad_toe(self):
        appels = Product("Appels", 5, 0.75)
        appels.voeg_voorraad_toe(5)
        self.assertEqual(appels.aantal, 10)

    def test_voeg_voorraad_toe_negatief(self):
        appels = Product("Appels", 5, 0.75)
        appels.voeg_voorraad_toe(-3)
        self.assertEqual(appels.aantal, 5)

    def test_voeg_voorraad_toe_nul(self):
        appels = Product("Appels", 5, 0.75)
        appels.voeg_voorraad_toe(0)
        self.assertEqual(appels.aantal, 5)
    
    def test_maak_product(self):
        producten = []

        maak_product(producten, "Ballen", 13, 2.30)
        self.assertEqual(len(producten), 1)
        self.assertEqual(producten[0].naam, "Ballen")
        self.assertEqual(producten[0].aantal, 13)
        self.assertEqual(producten[0].prijs, 2.30)


if __name__ == "__main__":
    unittest.main()