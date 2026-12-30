import unittest
from soir import lecture


class T(unittest.TestCase):
    def test_equilibre(self):
        self.assertLess(lecture(210, 525, 40, 15)["resultat"], 0)
        self.assertGreater(lecture(210, 525, 40, 16)["resultat"], 0)
    def test_roas_minimum(self): self.assertEqual(lecture(0, 0, 0, 0)["roas_minimum"], 3.34)
    def test_blocages(self):
        for x, mot in (((30, 75, 0, 0), "trop tôt"), ((90, 225, 3, 1), "fiche"), ((90, 225, 20, 1), "paiement"),
                       ((90, 225, 20, 3), "trop chère"), ((90, 225, 20, 8), "remboursée")):
            self.assertIn(mot, lecture(*x)["bloque"])


if __name__ == "__main__":
    unittest.main()
