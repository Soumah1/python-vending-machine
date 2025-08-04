def afficher_menu(boissons):
    print("\n=== MENU DU DISTRIBUTEUR ===")
    for code, (nom, prix) in boissons.items():
        print(f"{code}. {nom} - {prix:.2f} $")
    print("Q. Quitter")

def demander_choix(boissons):
    choix = input("\nEntrez le code de la boisson souhaitée : ")
    if choix == 'Q':
        return 'Q'
    elif choix in boissons:
        return choix
    else:
        print(" Choix invalide.")
        return None

def traitement_paiement(prix):
    try:
        montant = float(input(f" Insérez {prix:.2f} $ : "))
        if montant < prix:
            print(" Montant insuffisant. Paiement annulé.")
            return False, 0.0
        else:
            rendu = montant - prix
            return True, rendu
    except ValueError:
        print(" Entrée non valide. Paiement annulé.")
        return False, 0.0

def distributeur():
    boissons = {
        '1': ("Coca-Cola", 2.00),
        '2': ("Fanta", 1.80),
        '3': ("Eau", 1.00),
        '4': ("Café", 1.50)
    }

    while True:
        afficher_menu(boissons)
        choix = demander_choix(boissons)

        if choix == 'Q':
            print(" Merci et à bientôt !")
            break
        elif choix:
            nom, prix = boissons[choix]
            print(f" Vous avez choisi : {nom} ({prix:.2f} $)")
            ok, monnaie = traitement_paiement(prix)
            if ok:
                print(f" Voici votre {nom}.")
                if monnaie > 0:
                    print(f" Monnaie rendue : {monnaie:.2f} $")
            else:
                print(" Transaction échouée.")

# Lancer le programme
distributeur()
