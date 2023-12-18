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