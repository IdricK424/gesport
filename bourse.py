"""fichier bourse"""
import json
import datetime
import exceptions as ex
import requests

class Bourse:
    """Classe bourse"""
    def __init__(self):
        """Vous pouvez initialiser des variables nécessaires ici"""
        self.date = datetime.date.today()

    def prix(self, symbole, date):
        """Methode prix"""
        date_aujourdhui = datetime.date.today()
        if date > date_aujourdhui:
            raise ex.ErreurDate("La date spécifiée est postérieure à la date du jour.")
        date_début = date.strftime('%Y-%m-%d')
        date_fin = date_aujourdhui.strftime('%Y-%m-%d')
        historiques = self.produire_historique(symbole, date_début, date_fin, 'fermeture')
        valeur = self.prix_recent(historiques, date)
        return valeur

    def produire_historique(self, symboles, début, fin, valeur_desiree):
        """fonction qui interagir avec le serveur du cours
        afin de récupérer l'historique des symboles désirés"""
        url = f'https://pax.ulaval.ca/action/{symboles}/historique/'
        params = {

            'début': début,
            'fin': fin,
        }
        response = requests.get(url=url, params=params)
        if response.status_code == 200:

            data = json.loads(response.text)
            historique = data.get('historique', {})
            result = [(date, values[valeur_desiree]) for date, values in historique.items()]
            return result
        raise ex.ErreurDate("La date spécifiée est postérieure à la date du jour.")

    def prix_recent(self, historique, date):
        """Methode prix recent"""
        for date_histo, valeur in historique:
            if date_histo <= date.strftime('%Y-%m-%d'):
                return valeur
            raise ex.ErreurDate("La date spécifiée est postérieure à la date du jour.")
