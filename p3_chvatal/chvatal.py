# chvatal.py
# Heuristique gloutonne de Chvátal pour le Set Cover pondéré (GL_C2)
# + borne supérieure initiale pour le Branch and Bound (P4)

def chvatal(instance):
    """
    instance = {
        'U': ['E1', 'E2', ...],
        'tests': [
            {'id': 't1', 'duree': 2, 'couvre': {'E1', 'E6'}},
            ...
        ]
    }
    Retourne (X, cout) :
      X    = liste d'indices de tests sélectionnés (0-based)
      cout = somme des durées des tests sélectionnés
    Lève ValueError si l'instance n'est pas couvrable.
    """
    U = set(instance['U'])
    tests = instance['tests']
    NC = set(U)                 # exigences non couvertes
    X = []                      # tests sélectionnés (indices)
    restants = list(range(len(tests)))

    while NC:
        meilleur = None
        meilleur_ratio = None

        for i in restants:
            gain = len(tests[i]['couvre'] & NC)
            if gain == 0:
                continue
            ratio = tests[i]['duree'] / gain
            # plus petit ratio ; en cas d'égalité, plus petit indice
            if (meilleur_ratio is None
                or ratio < meilleur_ratio
                or (ratio == meilleur_ratio and i < meilleur)):
                meilleur = i
                meilleur_ratio = ratio

        if meilleur is None:
            raise ValueError("Instance non couvrable : union des S_i != U")

        X.append(meilleur)
        NC -= tests[meilleur]['couvre']
        restants.remove(meilleur)

    cout = sum(tests[i]['duree'] for i in X)
    return X, cout


def borne_superieure_initiale(instance):
    """
    Point d'entrée pour P4 (Branch and Bound).
    Retourne (X, cout) de la solution de Chvátal, à utiliser comme UB initial.
    """
    return chvatal(instance)