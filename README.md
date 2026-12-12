# Distributeur de boissons en Python

Une simulation interactive pour travailler la validation des entrées, le paiement et le calcul de la monnaie.

## Essayer la version console

Depuis la racine du dépôt, avec Python 3 installé, lancer `python main.py` ou `python3 main.py`.

1. Choisir **4** pour un café à 1,50 $.
2. Saisir **2.00** comme montant versé.
3. Vérifier que la monnaie rendue est de **0,50 $**, puis saisir **Q** pour quitter.

## Reproduire les tests

```bash
python -m unittest -v
```

[Le test d’intégration](test_distributeur.py) lance le programme dans un processus séparé pour chaque scénario. Il vérifie le message affiché puis la sortie avec `Q`. Une seule méthode regroupe quatre sous-tests.

| Entrée | Résultat attendu |
| --- | --- |
| Café, paiement de 2,00 $ | Monnaie de 0,50 $ |
| Boisson à 2,00 $, paiement de 1,00 $ | Paiement refusé |
| Choix 5 | Choix invalide |
| Montant `abc` | Entrée non valide |

## Lire le code

- [main.py](main.py) sépare l’affichage du menu, la sélection et le traitement du paiement. Tester aussi un choix inconnu et un montant non numérique.
- [distributeur2.py](distributeur2.py) explore une interface graphique avec un solde et un rendu de monnaie. Cette variante importe le module `boisson`. La commande ci-dessus utilise la version console indépendante.
