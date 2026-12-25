import unittest, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from finance import calcul
from devis import devis
from base import noter, evolution, BAREME
class T(unittest.TestCase):
    def test_sac_109(self):  # chiffres du 24/12 : 23,08 € de reste
        self.assertAlmostEqual(calcul(109, 25.97, 18.20)["reste_avant_pub"], 23.08, delta=0.03)
    def test_vander(self):
        r = calcul(119.99, 42.60, 20, "taxes_comprises"); self.assertAlmostEqual(r["reste_avant_pub"], 37.23, delta=0.02)
        self.assertAlmostEqual(r["benefice_par_cac"][45], -7.77, delta=0.02)
    def test_trois_categories(self):
        self.assertAlmostEqual(calcul(119.99, 42.60, 20, categories=3)["reste_avant_pub"], 2.23, delta=0.02)
    def test_perte(self): self.assertIsNone(calcul(20, 30)["roas_rentabilite"])
    def test_mode_faux(self): self.assertRaises(ValueError, calcul, 50, 5, 5, "magie")
    def test_devis_lot(self):  # calcul à la main du 25/12, dossier à 21 € : 34,08 € rendu, 36,02 € avant pub
        d = devis(13.90 * 0.87, 60, 10, 89.90)
        self.assertAlmostEqual(d["rendu"], 34.08, delta=0.02); self.assertAlmostEqual(d["reste_avant_pub"], 36.02, delta=0.03)
    def test_devis_faux(self): self.assertRaises(ValueError, devis, 10, 10, 0, 89.90)
    def test_bareme(self): self.assertEqual(sum(BAREME.values()), 100)
    def test_sans_preuve_zero(self): self.assertEqual(noter({"rentabilite": {"points": 20}})["total"], 0)
    def test_confiance_faible_bloque(self):
        n = noter({c: {"points": m, "preuve": "u", "date": "2026-12-24", "etiquette": "Pas vérifié"} for c, m in BAREME.items()})
        self.assertEqual(n["total"], 100); self.assertFalse(n["prioritaire"])
    def o(self, *v): return [{"produit": "p", "signal": "s", "date": d, "valeur": x} for d, x in v]
    def test_trop_tot(self): self.assertIn("trop tôt", evolution(self.o(("2026-12-01", 1), ("2026-12-30", 9)))[0]["verdict"])
    def test_accelere(self): self.assertEqual(evolution(self.o(("2026-12-01", 10), ("2026-12-11", 12), ("2026-12-21", 30)))[0]["verdict"], "accélère")
    def test_ralentit(self): self.assertEqual(evolution(self.o(("2026-12-01", 10), ("2026-12-11", 28), ("2026-12-21", 30)))[0]["verdict"], "monte")
if __name__ == "__main__": unittest.main()
