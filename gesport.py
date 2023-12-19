import argparse
import json
import datetime
import numpy as np
import matplotlib.pyplot as plt
from portefeuille import Portefeuille, PortefeuilleGraphique
from bourse import Bourse

def analyser_commande():
    parser = argparse.ArgumentParser(description="Gestionnaire de portefeuille d'actions")
    subparsers = parser.add_subparsers(title="ACTIONS", dest="action")

    # Sous-commande pour déposer
    parser_deposer = subparsers.add_parser("déposer")
    parser_deposer.add_argument("--date", "-d", type=str, default=datetime.date.today().isoformat(),
                                 help="Date effective (par défaut, date du jour)")
    parser_deposer.add_argument("--quantité", "-q", type=float, default=1,
                                 help="Quantité désirée (par défaut: 1)")

    # Sous-commande pour acheter
    parser_acheter = subparsers.add_parser("acheter")
    parser_acheter.add_argument("--date", "-d", type=str, default=datetime.date.today().isoformat(),
                                help="Date effective (par défaut, date du jour)")
    parser_acheter.add_argument("--titres", "-t", nargs="+", required=True,
                                help="Le ou les titres à acheter")
    parser_acheter.add_argument("--quantité", "-q", type=float, default=1,
                                help="Quantité désirée (par défaut: 1)")

    # Sous-commande pour vendre
    parser_vendre = subparsers.add_parser("vendre")
    parser_vendre.add_argument("--date", "-d", type=str, default=datetime.date.today().isoformat(),
                               help="Date effective (par défaut, date du jour)")
    parser_vendre.add_argument("--titres", "-t", nargs="+", required=True,
                               help="Le ou les titres à vendre")
    parser_vendre.add_argument("--quantité", "-q", type=float, default=1,
                               help="Quantité désirée (par défaut: 1)")

    # Sous-commande pour lister
    parser_lister = subparsers.add_parser("lister")
    parser_lister.add_argument("--date", "-d", type=str, default=datetime.date.today().isoformat(),
                               help="Date effective (par défaut, date du jour)")
    parser_lister.add_argument("--titres", "-t", nargs="+",
                               help="Le ou les titres à lister")

    # Sous-commande pour projeter
    parser_projeter = subparsers.add_parser("projeter")
    parser_projeter.add_argument("--date", "-d", type=str, required=True,
                                help="Date future spécifiée pour la projection")
    parser_projeter.add_argument("--rendement", "-r", type=float, default=0,
                                help="Rendement annuel global (par défaut, 0)")
    parser_projeter.add_argument("--volatilité", "-v", type=float, default=0,
                                help="Indice de volatilité global sur le rendement annuel (par défaut, 0)")
    parser_projeter.add_argument("--titres", "-t", nargs="+",
                                help="Le ou les titres à considérer")

    # Arguments communs
    for subparser in [parser_deposer, parser_acheter, parser_vendre, parser_lister, parser_projeter]:
        subparser.add_argument("--portefeuille", "-p", type=str, default="folio",
                               help="Nom de portefeuille (par défaut, utiliser folio)")

    parser.add_argument("--graphique", "-g", action="store_true", default=False,
                        help="Affichage graphique (par défaut, pas d'affichage graphique)")

    args = parser.parse_args()
    return args

def main():
    args = analyser_commande()

    # Initialiser le portefeuille avec le nom spécifié ou utiliser "folio" par défaut
    if args.graphique:
        portefeuille = PortefeuilleGraphique(args.portefeuille)
    else:
        portefeuille = Portefeuille(args.portefeuille)

    bourse = Bourse()  # Initialiser la classe Bourse (ajoutez les paramètres nécessaires si besoin)

    # Exécuter l'action correspondante
    if args.action == "déposer":
        portefeuille.deposer(args.date, args.quantité)
    elif args.action == "acheter":
        portefeuille.acheter(args.date, args.titres, args.quantité, bourse)
    elif args.action == "vendre":
        portefeuille.vendre(args.date, args.titres, args.quantité, bourse)
    elif args.action == "lister":
        portefeuille.lister(args.date, args.titres, bourse)
    elif args.action == "projeter":
        portefeuille.projeter(args.date, args.rendement, args.volatilité, args.titres, bourse)

    # Sauvegarder le portefeuille après chaque action
    portefeuille.sauvegarder()

    # Affichage graphique si spécifié
    if args.graphique:
        if args.action == "lister":
            portefeuille.afficher_graphique_liste()
        elif args.action == "projeter":
            portefeuille.afficher_graphique_projection()

if __name__ == "__main__":
    main()