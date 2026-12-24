# generateur.py
# Générateur d'instances pour GL_C2 : petites / moyennes / grandes / réalistes

import random


def generer_instance(n_tests, m_exigences, densite=0.3, duree_max=20, seed=None):
    """
    Génère une instance couvrable (chaque exigence est couverte par >= 1 test).
    n_tests     : nombre de tests
    m_exigences : nombre d'exigences
    densite     : probabilité qu'un test couvre une exigence donnée
    duree_max   : durée maximale d'un test
    seed        : graine aléatoire (reproductibilité)
    """
    if seed is not None:
        random.seed(seed)

    U = [f"E{j+1}" for j in range(m_exigences)]
    tests = []
    for i in range(n_tests):
        couvre = {u for u in U if random.random() < densite}
        tests.append({
            'id': f"t{i+1}",
            'duree': random.randint(1, duree_max),
            'couvre': couvre,
        })

    # Garantir la couvrabilité : chaque exigence doit être couverte
    couvertes = set().union(*(t['couvre'] for t in tests)) if tests else set()
    for u in U:
        if u not in couvertes:
            j = random.randrange(n_tests)
            tests[j]['couvre'].add(u)
            couvertes.add(u)

    return {'U': U, 'tests': tests}


def generer_realiste(n_tests, m_exigences, seed=None):
    """
    Variante 'réaliste' : durées asymétriques (beaucoup de tests courts,
    quelques tests E2E longs) et densités hétérogènes.
    """
    if seed is not None:
        random.seed(seed)

    U = [f"E{j+1}" for j in range(m_exigences)]
    tests = []
    for i in range(n_tests):
        # 80% de tests courts (1-5 min), 20% de tests longs (10-30 min)
        if random.random() < 0.8:
            duree = random.randint(1, 5)
            densite = random.uniform(0.1, 0.3)   # tests unitaires : couvrent peu
        else:
            duree = random.randint(10, 30)
            densite = random.uniform(0.5, 0.8)   # tests E2E : couvrent beaucoup
        couvre = {u for u in U if random.random() < densite}
        tests.append({'id': f"t{i+1}", 'duree': duree, 'couvre': couvre})

    couvertes = set().union(*(t['couvre'] for t in tests)) if tests else set()
    for u in U:
        if u not in couvertes:
            j = random.randrange(n_tests)
            tests[j]['couvre'].add(u)
            couvertes.add(u)

    return {'U': U, 'tests': tests}


# Tailles suggérées pour P5
PETITES  = [(5, 8), (8, 10), (10, 12)]
MOYENNES = [(20, 25), (30, 40), (50, 60)]
GRANDES  = [(100, 120), (200, 250), (500, 600)]


def generer_batterie(categories, seed_base=0):
    """Retourne une liste d'instances pour les catégories données."""
    instances = []
    for cat in categories:
        for (n, m) in cat:
            instances.append(generer_instance(n, m, seed=seed_base))
            seed_base += 1
    return instances