import argparse
import datetime
from portefeuille import Portefeuille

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

    args = parser.parse_args()
    return args

def main():
    args = analyser_commande()

    # Initialiser le portefeuille avec le nom spécifié ou utiliser "folio" par défaut
    portefeuille = Portefeuille(args.portefeuille)

    # Exécuter l'action correspondante
    if args.action == "déposer":
        portefeuille.deposer(args.date, args.quantité)
    elif args.action == "acheter":
        portefeuille.acheter(args.date, args.titres, args.quantité)
    elif args.action == "vendre":
        portefeuille.vendre(args.date, args.titres, args.quantité)
    elif args.action == "lister":
        portefeuille.lister(args.date, args.titres)
    elif args.action == "projeter":
        portefeuille.projeter(args.date, args.rendement, args.volatilité, args.titres)

    # Sauvegarder le portefeuille après chaque action
    portefeuille.sauvegarder()

if __name__ == "__main__":
    main()