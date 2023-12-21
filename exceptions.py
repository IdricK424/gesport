"""Module gestion des erreurs"""
class ErreurDate(RuntimeError):
    """Classe erreur"""

    def __init__(self, message):
        self.message = "Une erreur est survenue"

    def __str__(self):
        return f'{self.message}'

class ErreurQuantité(RuntimeError):
    """Classe erreur quantite"""
    def __init__(self, message):
        self.message = message

    def __str__(self):
        return f'{self.message}'

class LiquiditéInsuffisante(RuntimeError):
    """Classe liquidite insuffisante"""
    def __init__(self, message):
        self.message = message

    def __str__(self):
        return f'{self.message}'
