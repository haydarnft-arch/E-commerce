import datetime as dt, unittest
from suivi import bilan
D = dt.date(2027, 1, 5)
v = lambda n: [(D, "vente", 89.99, 57.07)] * n


class T(unittest.TestCase):
    def test_vide(self): self.assertEqual(bilan([])["caisse"], 600)
    def test_resultat(self): self.assertEqual(bilan(v(2) + [(D, "frais", 20, 0)], aujourdhui=D)["resultat"], 45.84)
    def test_stop_pub(self): self.assertIn("STOP PUB : 90 € dépensés sans vente", bilan([(D, "pub", 90, 0)])["alertes"])
    def test_retours(self):
        r = [(D, "retour", 89.99, 0)]
        self.assertFalse(any("PAUSE" in x for x in bilan(v(10) + r * 2, aujourdhui=D)["alertes"]))
        self.assertTrue(any("PAUSE" in x for x in bilan(v(10) + r * 3, aujourdhui=D)["alertes"]))
    def test_jour_30(self):
        for n, mot in ((2, "arrête"), (3, "gratuit"), (8, "continue")):
            self.assertTrue(any(mot in x for x in bilan(v(n), aujourdhui=D + dt.timedelta(30))["alertes"]))


if __name__ == "__main__":
    unittest.main()
