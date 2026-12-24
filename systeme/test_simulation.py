import pathlib, sys, time, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import simulation as S
from finance import calcul
A, B = S.voie_chine(119.99), S.voie_ue(26, 89.99, 4)
class T(unittest.TestCase):
    def test_depart_chine(self): self.assertAlmostEqual(S.depart(A), 270 + 25 + 62.60)
    def test_depart_lot(self): self.assertAlmostEqual(S.depart(B), 270 + 25 + 4 * (26 * 1.2 + 5))
    def test_meme_graine(self): self.assertEqual(S.resume(A, 10, .15, 90, 30), S.resume(A, 10, .15, 90, 30))
    def test_autre_graine(self): self.assertNotEqual(S.resume(A, 10, .15, 90, 30, 1), S.resume(A, 10, .15, 90, 30, 2))
    def test_zero_vente(self):  # il manque les frais, l'échantillon et 1 € de Shopify
        self.assertAlmostEqual(S.essai(A, 0, .15, 0, 1)["resultat"], -358.60)
    def test_sans_retour_egale_finance(self):  # chaque vente rapporte exactement le reste de finance.py
        for sc in (A, S.voie_chine(99.99), S.voie_chine(119.99, "chine_tva_vente")):
            x = S.essai(sc, 3, 0, 0, 1); reste = S.couts(sc)["reste_avant_pub"]
            self.assertEqual(x["livrees"], 3); self.assertAlmostEqual(x["resultat"], -358.60 + 3 * reste)
    def test_lot_egale_finance(self):  # B : même règle, en ajoutant les invendus
        for g in range(30):
            x = S.essai(B, 10, 0, 0, g); reste = calcul(89.99, 26, 10, "entrepot_ue")["reste_avant_pub"]
            self.assertAlmostEqual(x["resultat"], -296 + x["livrees"] * reste - (x["invendus"] + 1) * S.cout_piece(B))
    def test_retours_en_moyenne(self):
        n, t = 10, 3000
        m = sum(S.essai(A, n, .15, 0, g)["resultat"] for g in range(t)) / t
        self.assertAlmostEqual(m, -358.60 + n * S.couts(A, .15)["reste_avant_pub"], delta=8)
    def test_pub_coute_son_montant(self):
        self.assertAlmostEqual(S.essai(A, 3, 0, 0, 1)["resultat"] - S.essai(A, 3, 0, 90, 1)["resultat"], 90)
    def test_ventes_servies_ou_perdues(self):
        for g in range(50):
            x = S.essai(B, 25, .15, 0, g); self.assertEqual(x["livrees"] + x["perdues"] + x["annulees"], 25)
    def test_budget_trop_petit(self): self.assertEqual(S.essai(A, 3, 0, 0, 1, {**S.HYP, "budget": 300})["manque"], 0)
    def test_versement_lent_vide_la_caisse(self):
        lent = {**S.HYP, "versement": 14}
        self.assertGreater(S.resume(A, 25, .05, 0, 60, h=lent)["part_manque"], S.resume(A, 25, .05, 0, 60)["part_manque"])
    def test_seuil(self):
        n = S.seuil(A, .15); reste = S.couts(A, .15)["reste_avant_pub"]
        self.assertGreaterEqual(n * reste, 358.60); self.assertLess((n - 1) * reste, 358.60)
    def test_seuil_impossible(self): self.assertIsNone(S.seuil(S.voie_chine(99.99, "chine_tva_vente"), .05))
    def test_minimum_commande(self):
        self.assertTrue(S.resume(S.voie_ue(20, 89.99, 4), 3, 0, 0, 2)["sous_minimum"])
        self.assertFalse(S.resume(B, 3, 0, 0, 2)["sous_minimum"])
    def test_tailles_font_perdre_des_ventes(self):
        self.assertGreater(S.resume(B, 10, 0, 0, 60, h={**S.HYP, "tailles": True})["perdues"], S.resume(B, 10, 0, 0, 60)["perdues"])
    def test_tous_les_cas_vite(self):
        t = time.time(); self.assertEqual(len(S.tout(20)), (4 + 18) * 2 * 3 * 3); self.assertLess(time.time() - t, 15)
if __name__ == "__main__": unittest.main()
