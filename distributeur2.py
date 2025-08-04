import boisson as tk
from boisson import messagebox, ttk


class DistributeurBoissonsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Distributeur de Boissons")
        self.root.geometry("600x400")

        # Configuration du style
        self.style = ttk.Style()
        self.style.configure('TButton', font=('Helvetica', 12), padding=10)
        self.style.configure('Title.TLabel', font=('Helvetica', 16, 'bold'))
        self.style.configure('Info.TLabel', font=('Helvetica', 12))

        # Variables d'état
        self.argent_insere = 0.0
        self.boissons = {
            '1': {'nom': 'Eau', 'prix': 1.00, 'quantite': 10, 'image': '💧'},
            '2': {'nom': 'Soda', 'prix': 1.50, 'quantite': 8, 'image': '🥤'},
            '3': {'nom': 'Jus d\'orange', 'prix': 2.00, 'quantite': 5, 'image': '🍊'},
            '4': {'nom': 'Café', 'prix': 1.20, 'quantite': 7, 'image': '☕'}
        }

        # Création de l'interface
        self.creer_interface()

    def creer_interface(self):
        # Frame principale
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(expand=True, fill=tk.BOTH)

        # Titre
        ttk.Label(main_frame, text="DISTRIBUTEUR DE BOISSONS", style='Title.TLabel').grid(row=0, column=0, columnspan=3,
                                                                                          pady=10)

        # Affichage de l'argent inséré
        self.argent_label = ttk.Label(main_frame, text="Montant inséré: 0.00€", style='Info.TLabel')
        self.argent_label.grid(row=1, column=0, columnspan=3, pady=10)

        # Boutons pour insérer de l'argent
        ttk.Label(main_frame, text="Insérer de l'argent:", style='Info.TLabel').grid(row=2, column=0, columnspan=3,
                                                                                     pady=5)

        pieces_frame = ttk.Frame(main_frame)
        pieces_frame.grid(row=3, column=0, columnspan=3, pady=10)

        pieces = [0.05, 0.10, 0.20, 0.50, 1.00, 2.00]
        for i, montant in enumerate(pieces):
            ttk.Button(pieces_frame, text=f"{montant}€",
                       command=lambda m=montant: self.inserer_argent(m)).grid(row=0, column=i, padx=5)

        # Séparateur
        ttk.Separator(main_frame, orient=tk.HORIZONTAL).grid(row=4, column=0, columnspan=3, pady=20, sticky="ew")

        # Affichage des boissons
        ttk.Label(main_frame, text="Choisissez votre boisson:", style='Info.TLabel').grid(row=5, column=0, columnspan=3)

        boissons_frame = ttk.Frame(main_frame)
        boissons_frame.grid(row=6, column=0, columnspan=3, pady=10)

        # Création des boutons pour chaque boisson
        self.boutons_boissons = {}
        for i, (code, boisson) in enumerate(self.boissons.items()):
            frame = ttk.Frame(boissons_frame, borderwidth=2, relief="groove", padding=10)
            frame.grid(row=i // 2, column=i % 2, padx=10, pady=10, sticky="nsew")

            ttk.Label(frame, text=f"{boisson['image']} {boisson['nom']}", font=('Helvetica', 14)).pack()
            ttk.Label(frame, text=f"Prix: {boisson['prix']:.2f}€").pack()
            ttk.Label(frame, text=f"Stock: {boisson['quantite']}").pack()

            btn = ttk.Button(frame, text="Sélectionner",
                             command=lambda c=code: self.selectionner_boisson(c),
                             state=tk.NORMAL if boisson['quantite'] > 0 else tk.DISABLED)
            btn.pack(pady=5)
            self.boutons_boissons[code] = btn

        # Bouton pour rendre la monnaie
        ttk.Button(main_frame, text="Rendre la monnaie", command=self.rendre_monnaie).grid(row=7, column=0,
                                                                                           columnspan=3, pady=20)

    def inserer_argent(self, montant):
        self.argent_insere += montant
        self.argent_label.config(text=f"Montant inséré: {self.argent_insere:.2f}€")
        self.verifier_solde()

    def verifier_solde(self):
        # Active/désactive les boutons selon le solde et la disponibilité
        for code, boisson in self.boissons.items():
            if boisson['quantite'] > 0 and self.argent_insere >= boisson['prix']:
                self.boutons_boissons[code]['state'] = 'normal'  # Bouton actif
            else:
                self.boutons_boissons[code]['state'] = 'disabled'  # Bouton inactif

    def selectionner_boisson(self, code):
        boisson = self.boissons[code]

        if boisson['quantite'] <= 0:
            messagebox.showwarning("Indisponible", f"Désolé, {boisson['nom']} est épuisée.")
            return

        if self.argent_insere < boisson['prix']:
            manquant = boisson['prix'] - self.argent_insere
            messagebox.showwarning("Solde insuffisant", f"Il manque {manquant:.2f}€ pour {boisson['nom']}.")
            return

        # Déduire le prix et mettre à jour le stock
        self.argent_insere -= boisson['prix']
        boisson['quantite'] -= 1

        # Mettre à jour l'interface
        self.argent_label.config(text=f"Montant inséré: {self.argent_insere:.2f}€")
        self.verifier_solde()

        # Afficher le message de distribution
        messagebox.showinfo("Boisson servie", f"Voici votre {boisson['nom']} {boisson['image']}!")

        # Si monnaie restante, proposer de la rendre
        if self.argent_insere > 0:
            self.rendre_monnaie()

    def rendre_monnaie(self):
        if self.argent_insere <= 0:
            messagebox.showinfo("Monnaie", "Aucune monnaie à rendre.")
            return

        monnaie_rendue = self.argent_insere
        self.argent_insere = 0.0
        self.argent_label.config(text=f"Montant inséré: 0.00€")
        self.verifier_solde()

        messagebox.showinfo("Monnaie rendue", f"Monnaie rendue: {monnaie_rendue:.2f}€")


if __name__ == "__main__":
    root = tk.Tk()
    app = DistributeurBoissonsApp(root)
    root.mainloop()