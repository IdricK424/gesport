"""methode portefeuile"""
import datetime
import json
import bourse as b
import exceptions as ex
import numpy as np
import matplotlib.pyplot as plt


todays = datetime.date.today()
class Portefeuille(b.Bourse):
    """classe portefeuille"""

    def __init__(self, bourse, nom_portefeuille = None):
        """Constructeur"""
        self.bourse = bourse
        self.liquidites = 0
        self.titre = {}
        self.nom_portefeuille = nom_portefeuille or 'folio'
        self.contenu = self.lire_json()
        super().__init__(self)

    def déposer(self, montant, date_dep):
        """Methode deposer"""
        if date_dep is None:
            date_dep = todays
        if date_dep > todays:
            raise ex.ErreurDate("La date spécifiée doit être dans le futur pour la projection.")
        self.liquidites += montant
        self.contenu = self.écrire_json(self.nom_portefeuille)

    def solde(self, date_s):
        """Methode solde"""
        if date_s is None:
            date_s = todays
        if date_s > todays:
            raise ex.ErreurDate("La date spécifiée doit être dans le futur pour la projection.")
        return self.liquidites

    def acheter(self, symbole, quantité, date_a):
        """Methode acheter"""
        if date_a is None:
            date_a = todays
        if date_a > todays:
            raise ex.ErreurDate("La date spécifiée doit être dans le futur pour la projection.")
        prix_achat = self.bourse.prix(symbole, date_a) * quantité

        if prix_achat > self.liquidites:
            raise ex.ErreurQuantité("Fonds insuffisants pour effectuer l'achat.")
        self.liquidites -= prix_achat
        if symbole not in self.titre:
            self.titre[symbole] = 0
        self.titre[symbole] += quantité
        self.contenu = self.écrire_json(self.nom_portefeuille)

    def vendre(self, symbole, quantité, date_v):
        """Methode vendre"""
        if date_v is None:
            date_v = todays
        if date_v > todays:
            raise ex.ErreurDate("La date spécifiée est postérieure à la date du jour.")
        if symbole not in self.titre or self.titre[symbole] < quantité:
            raise ex.ErreurQuantité("Quantité insuffisante de titres à vendre.")
        prix_vente = self.bourse.prix(symbole, date_v) * quantité
        self.liquidites += prix_vente
        self.titre[symbole] -= quantité
        self.contenu = self.écrire_json(self.nom_portefeuille)

    def valeur_totale(self, date_vt):
        """Methode valeur totale"""
        if  date_vt is None:
            date_vt = todays
        elif date_vt > todays:
            raise ex.ErreurDate("La date spécifiée est postérieure à la date du jour.")
        total_liquidites = self.solde(date_vt)
        for symbole, quantite in self.titre.items():
            prix_unitaire = self.bourse.prix(symbole, date_vt)
            total_liquidites += quantite * prix_unitaire
        return total_liquidites

    def valeur_des_titres(self, symboles, date_vdt):
        """Methode valeur des titres"""
        if date_vdt is None:
            date_vdt = todays
        elif date_vdt > todays:
            raise ex.ErreurDate("La date spécifiée est postérieure à la date du jour.")
        total_titres = 0
        for symbole in symboles:
            if symbole in self.titre:
                prix = self.bourse.prix(symbole, date_vdt)
                total_titres += prix * self.titre[symbole]
        return total_titres

    def titres(self, date_t):
        """Methode titres"""
        if date_t is None:
            date_t = todays
        if date_t > todays:
            raise ex.ErreurDate("La date spécifiée doit être dans le futur pour la projection.")
        return self.titre

    def valeur_projetée(self, date_pro, rendement):
        """Methode valeur projetee"""
        date1 = date_pro.year - todays.year
        date2 = (date_pro - todays).days
        if date_pro <= datetime.date.today():
            raise ex.ErreurDate("La date spécifiée doit être dans le futur pour la projection.")
        total_projetee = self.valeur_totale(date_pro)
        if isinstance(rendement, float):
            total_projetee *= (1 + rendement / 100) ** date1
            total_projetee += 365 * self.liquidites * rendement / 100 * date2
        elif isinstance(rendement, dict):
            for symbole, quantite in self.titre.items():
                rendement_titre = rendement.get(symbole, 0)
                prix_titre = self.bourse.prix(symbole, date_pro)
                total_projetee += quantite * prix_titre * (1 + rendement_titre / 100) ** date1
            total_projetee += 365 * self.liquidites * rendement.get('liquidites', 0) / 100 * date2
        return total_projetee

    def lire_json(self):
        """Methode lire json"""
        lire_fichier = f"{self.nom_portefeuille}"
        with open(lire_fichier, 'r'):
            contenu = json.load(lire_fichier)
        return contenu

    def écrire_json(self):
        """Methode ecrire json"""
        ecrire_fichier = f"{self.nom_portefeuille}"
        with open(ecrire_fichier, 'w'):
            json.dumps(self.contenu, ecrire_fichier)

class PortefeuilleGraphique(Portefeuille):
    """Affichage graphique"""

    def lister(self, date=None, symboles=None):
        """Methode lister"""
        if date is None:
            date = datetime.date.today()
        elif date > datetime.date.today():
            raise ex.ErreurDate("La date spécifiée est postérieure à la date du jour.")
        if symboles is None:
            symboles = list(self.titres.keys())
        for symbole in symboles:
            historique = self.bourse.produire_historique(symbole, date,
        datetime.date.today(), 'fermeture')
            dates = [d[0] for d in historique]
            valeurs = [d[1] for d in historique]
            plt.plot(dates, valeurs, label=symbole)
        plt.xlabel('Date')
        plt.ylabel('Valeur de l\'action')
        plt.legend()
        plt.title('Historique des valeurs des actions')
        plt.show()
        self.contenu = self.écrire_json(self.nom_portefeuille)

    def projeter(self, date, rendement, volatilite, symboles=None):
        """Fonction projeter"""
        if date <= datetime.date.today():
            raise ex.ErreurDate("La date spécifiée doit être dans le futur pour la projection.")
        if symboles is None:
            symboles = list(self.titres.keys())
        rendements = {}
        for symbole in symboles:
            if f'{symbole}({rendement},{volatilite})' in rendement:
                rendements[symbole] = (float(rendement), float(volatilite))
            else:
                rendements[symbole] = (0, 0)
        projections = []
        for _ in range(1000):
            rendmt = rendements.get('liquidites', 0)[0] / 100 * (date - datetime.date.today()).days
            total_projetee = 0
            for symbole, (mu, sigma) in rendements.items():
                quantite = self.titres.get(symbole, 0)
                prix_titre = self.bourse.prix(symbole, date)
                rendement_aleatoire = np.random.normal(mu, sigma)
                total_projetee += quantite * prix_titre * (1 + rendement_aleatoire / 100)
            total_projetee += 365 * self.liquidites * rendmt
            projections.append(total_projetee)
        q1, q2, q3 = np.percentile(projections, [25, 50, 75])
        print(f"Quartiles des projections (25% - 50% - 75%): {q1:.2f} - {q2:.2f} - {q3:.2f}")
        plt.plot(range(1000), projections)
        plt.xlabel('Projection')
        plt.ylabel('Valeur projetée')
        plt.title('Projections des valeurs des titres')
        plt.show()
        self.contenu = self.écrire_json(self.nom_portefeuille)
