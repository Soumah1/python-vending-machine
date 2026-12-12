"""Tests du parcours console, à lancer avec python -m unittest -v."""
from pathlib import Path
import subprocess
import sys
import unittest


class TestDistributeur(unittest.TestCase):
    def test_parcours(self):
        cas = [
            ("4\n2.00\nQ\n", "Monnaie rendue : 0.50 $"),
            ("1\n1\nQ\n", "Montant insuffisant"),
            ("5\nQ\n", "Choix invalide"),
            ("2\nabc\nQ\n", "Entrée non valide"),
        ]
        for saisie, attendu in cas:
            with self.subTest(saisie=saisie):
                resultat = subprocess.run(
                    [sys.executable, "-X", "utf8", str(Path(__file__).with_name("main.py"))],
                    input=saisie, capture_output=True, encoding="utf-8", timeout=5, check=True,
                )
                self.assertIn(attendu, resultat.stdout)
                self.assertIn("Merci et à bientôt", resultat.stdout)
