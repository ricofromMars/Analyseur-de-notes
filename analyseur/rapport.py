from pathlib import Path
from analyseur.stats import calcul_pourcentage

def enregistrer_rapport(stats:dict, mentions:dict):
    # Créer le chemin du fichier
    p = Path('output') / 'rapport.txt'

    # Ouvrir le fichier en écriture (crée ou overwrite le fichier)
    try:
        p.parent.mkdir(parents=True, exist_ok=True)  # crée le dossier
        with open(p, 'w', encoding='utf-8') as f:
            # Ecrire le rapport
            # En-tête
            entete = "     RAPPORT D'ANALYSE DES NOTES    "
            f.write(f"{"="*(len(entete))}\n{entete}\n{"="*(len(entete))}\n")
            # Statistiques
            f.write(f"Classe       : {stats['classe']}\n")
            f.write(f"Nb élèves    : {stats['nombre_eleves']}\n")
            f.write(f"Moyenne      : {stats['moyenne']} / 20\n")
            f.write(f"Médiane      : {stats['mediane']}\n")
            f.write(f"Note Max     : {stats['note_max']['note']} ({stats['note_max']['nom']})\n")
            f.write(f"Note Min     : {stats['note_min']['note']} ({stats['note_min']['nom']})\n\n")
            # Mentions
            f.write("--- Répartition par mentions ---\n")
            for mention, compte in mentions.items():
                f.write(f"{mention:<15}: {compte:>5} élève(s) ({calcul_pourcentage(stats['nombre_eleves'], mentions[mention])}%)\n")

    except OSError as e:
        print(f"[ALERTE] Impossible d'écrire le rapport : {e}")
    
    else:
        print(f"[INFO] Rapport généré: {p}")

def lire_rapport():
    # Crée le chemin du fichier
    p = Path('output') / 'rapport.txt'

    # Tente de lire le fichier
    try:
        rapport = p.read_text(encoding='utf-8')
        print(rapport)
        
    except FileNotFoundError:
        print("[ALERTE] Le fichier n'existe pas.")