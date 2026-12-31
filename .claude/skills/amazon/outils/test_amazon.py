"""python3 .claude/skills/amazon/outils/test_amazon.py"""
import pathlib, subprocess, sys, tempfile, unittest
from chiffres import chiffres
ICI = pathlib.Path(__file__).resolve().parent


class T(unittest.TestCase):
    def test_pagelune(self):
        r = chiffres(44.99, 14.97, 34.99, 11.58)
        self.assertEqual((r["marge_lot"], r["cout_max_google"], r["roas_minimum"]), (16.64, 13.46, 3.34))
        self.assertEqual((r["clics"], r["pub_payee"], r["ventes_equilibre"]), (525, 259.56, 16))
        self.assertEqual(r["economie_affichee"], 24.99)

    def test_alertes(self):
        self.assertIn("perd", chiffres(20, 25, 15, 8)["alertes"][0])
        self.assertTrue(any("moins que l'unité" in t for t in chiffres(30, 14, 34.99, 7)["alertes"]))

    def test_demarrer(self):
        with tempfile.TemporaryDirectory() as d:
            subprocess.run([sys.executable, ICI / "demarrer.py", "essai", "Miaou", "griffoir-miaou", "--dans", d], check=True, capture_output=True)
            b = pathlib.Path(d) / "essai/boutique"
            for f in (b / "theme").rglob("*"):
                if f.is_file():
                    self.assertNotRegex(f.read_text(encoding="utf-8").lower(), r"pagelune|page-lune|69752\d+|\[lien", str(f))
            liste = (b / "A-CHANGER.md").read_text(encoding="utf-8")
            for mot in ("Voir les 7 histoires", "Lot de 2", "[À REMPLIR]"):
                self.assertTrue(mot in liste, mot)


if __name__ == "__main__":
    unittest.main()
