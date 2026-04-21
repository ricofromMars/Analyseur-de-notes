# analyseur/__init__.py
from .lecteur import lire_notes
from .stats   import calcul_stats, calcul_repartition, calcul_pourcentage
from .rapport import enregistrer_rapport, lire_rapport

__all__ = [
    "lire_notes",
    "calcul_stats",
    "calcul_repartition",
    "calcul_pourcentage",
    "enregistrer_rapport",
    "lire_rapport",
]
__version__ = "1.0.0"