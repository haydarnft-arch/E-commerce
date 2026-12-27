import unittest, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import suggestions as s
class T(unittest.TestCase):
    def test_contient(self):
        self.assertTrue(s.contient("arbres à chats pas cher", "arbre à chat"))
        self.assertTrue(s.contient("tapis de voiture sur mesure", "tapis voiture"))
        self.assertFalse(s.contient("arbre généalogique", "arbre à chat"))
        self.assertFalse(s.contient("", "arbre"))
    def test_intention(self):
        self.assertEqual(s.intention(["gourde prix", "gourde décathlon", "gourde définition"]), 2)
    def test_mesurer(self):
        rep = lambda q: ["gouter", "gourde inox"] if len(q) >= 4 else ["goudurix"]
        m = s.mesurer("gourde", rep)
        self.assertEqual((m["lettres"], m["rang"], m["suggestions"]), (4, 2, 1))
    def test_jamais_propose(self):
        self.assertIsNone(s.mesurer("zzzz", lambda q: ["autre"])["lettres"])
if __name__ == "__main__": unittest.main()
