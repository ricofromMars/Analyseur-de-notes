# -*- coding: UTF-8 -*-

import csv
from pathlib import Path

class InvalidFileError(Exception):
    pass

def lire_notes(file):
    """Lit un fichier CSV de notes et retourne une liste de dicts propre

    Args:
        file (_type_): str

    Raises:
        ValueError: type de fichier incorrect
        ValueError: valeur de note incorrecte
        InvalidFileError: fichier introuvable

    Returns:
        _type_: list[dict]
    """
    # Créer l'objet Path
    file_path = Path(file)

    # Vérifier si le fichier est un fichier csv
    if file_path.suffix != ".csv":
        raise ValueError("Type de fichier incorrect.")
    
    # Récuperer les données
    eleves = []

    try:
        with open(file_path, 'r', newline='', encoding='utf-8') as csvFile:
            reader = csv.DictReader(csvFile)

            # Convertir les notes en float
            for row in reader:
                try:
                    note = float(row['note'])
                    if note<0 or note >20:
                        raise ValueError(f"Note invalide: {note}")
                    eleves.append({'nom': row['nom'].strip(),
                        'note': note,
                        'classe': row['classe'].strip()})
                    
                except ValueError as e:
                    print(f"[ERREUR] Ligne ignorée: {e}")

    except FileNotFoundError:
        raise InvalidFileError(f"Fichier Introuvable: {file_path}")
    else:
        return eleves  
    
if __name__ == "__main__":

    eleves = lire_notes("./datas/notes.csv")

    for row in eleves:
        print(f"{row['nom']}\t\t{row['note']}\t\t{row['classe']}")