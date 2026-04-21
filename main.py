import sys
from analyseur import lire_notes
from analyseur import calcul_stats
from analyseur import calcul_repartition
from analyseur import enregistrer_rapport
from analyseur import lire_rapport
import time

if __name__ == "__main__":
    # Début du timer
    str_time = time.time()
    # Récupération du nom de fichier s'il est passé en paramètre
    if len(sys.argv)>1:
        fichier_notes = sys.argv[1]
    else:
        fichier_notes = "datas/notes.csv"

    # Lecture du fichier CSV et récupération de la liste des élèves
    print(f"[INFO] Lecture fu fichier {fichier_notes}...")

    eleves = lire_notes(fichier_notes)

    print(f"[INFO] {len(eleves)} élèves chargés avec succès.")

    # Calcul des statistiques de la classe
    print("[INFO] Calcul des statistiques...")

    statsClasse = calcul_stats(eleves)

    mentionsClasse = calcul_repartition(eleves)

    # Enregistre le rapport
    enregistrer_rapport(statsClasse, mentionsClasse)

    # Affiche le rapport
    lire_rapport()

    # Calcul du temps d'exécution
    print(f"[INFO] Terminé en {round(time.time()-str_time, 3)}s")