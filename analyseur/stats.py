from statistics import mean, median

def calcul_stats(liste_eleves: list[dict]) -> dict:
    """Calcul des statistiques de la classe

    Args:
        liste_eleves (list[dict]): liste des élèves, des notes et de la classe
    Returns:
        dict: nombre d'élèves, moyenne de la classe, note médiane, note max et note min
    """
    # Création de la liste des notes
    notes = [row['note'] for row in liste_eleves]
    classe = liste_eleves[0]['classe']

    # Calculs des statistiques
    moyenne = round(mean(notes), 1)
    mediane = round(median(notes), 1)
    eleve_max = max(liste_eleves, key=lambda e: e['note'])
    eleve_min = min(liste_eleves, key=lambda e: e['note'])
    nombre_eleves = len(notes)

    return {'classe' : classe,
        'nombre_eleves': nombre_eleves,
        'moyenne': moyenne,
        'mediane': mediane,
        'note_max': eleve_max,
        'note_min': eleve_min}

def calcul_repartition(liste_eleves : list[dict]) -> dict:
    """Calcul la répartition des élèves selon les mentions obtenues

    Args:
        liste_eleves (list[dict])

    Returns:
        dict
    """
    # Répartition par mentions
    # 1 à 4 : Insuffisant
    # 5 à 8 : Passable
    # 9 à 12 : Assez bien
    # 13 à 16 : Bien
    # 17 à 20 : Très bien 
    
    libellesMentions = ['Insuffisant', 'Passable', 'Assez bien', 'Bien', 'Très bien']

    tableauMentions = {libelle:0 for libelle in libellesMentions}

    for row in liste_eleves:
        if row['note'] <5:
            tableauMentions['Insuffisant'] += 1
        elif row['note']<9:
            tableauMentions['Passable'] += 1
        elif row['note']<13:
            tableauMentions['Assez bien'] +=1
        elif row['note']<17:
            tableauMentions['Bien'] += 1
        else:
            tableauMentions['Très bien'] += 1

    return tableauMentions

def calcul_pourcentage(total, partie):
    """Calcul de pourcentage

    Args:
        total (_type_)
        partie (_type_)

    Returns:
        _type_: float
    """
    return round((partie/total)*100, 1)