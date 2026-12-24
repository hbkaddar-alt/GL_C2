"""Branch & Bound exact pour le Weighted Set Cover (P4).
La borne superieure initiale provient directement de P3 (chvatal.py).
"""
from p3_chvatal.chvatal import borne_superieure_initiale


def branch_and_bound(instance, utiliser_chvatal=True):
    U = set(instance['U'])
    tests = instance['tests']
    n = len(tests)
    if not U:
        return {'solution': [], 'cout': 0, 'UB_initiale': 0, 'trace': [],
                'visites': 0, 'developpes': 0, 'R1': 0, 'R2': 0}

    # Vérification préalable de la couvrabilité.
    union = set().union(*(t['couvre'] for t in tests)) if tests else set()
    if not U <= union:
        raise ValueError('Instance non couvrable : certaines exigences ne sont couvertes par aucun test.')

    if utiliser_chvatal:
        best_solution, best_cost = borne_superieure_initiale(instance)
        initial_ub = best_cost
    else:
        best_solution, best_cost = list(range(n)), sum(t['duree'] for t in tests)
        initial_ub = best_cost

    trace = []
    stats = {'visites': 0, 'developpes': 0, 'R1': 0, 'R2': 0}
    next_id = 0

    def visit(selected, forbidden, covered, cost, parent=None, decision='Racine'):
        nonlocal best_solution, best_cost, next_id
        node_id = next_id
        next_id += 1
        stats['visites'] += 1
        entry = {'id': node_id, 'parent': parent, 'decision': decision,
                 'cout': cost, 'couvertes': sorted(covered), 'statut': 'En cours',
                 'LB': None, 'UB': best_cost}
        trace.append(entry)

        if covered >= U:
            entry['statut'] = 'Solution'
            if cost < best_cost:
                best_cost = cost
                best_solution = list(selected)
            entry['UB'] = best_cost
            return

        remaining = U - covered
        available = [i for i in range(n) if i not in selected and i not in forbidden]
        candidates_by_req = {
            e: [i for i in available if e in tests[i]['couvre']]
            for e in remaining
        }
        if any(not candidates_by_req[e] for e in remaining):
            entry['statut'] = 'Elague R1 (impossible)'
            stats['R1'] += 1
            return

        # Borne inferieure admissible : max des couts minimaux requis
        # pour couvrir chaque exigence restante.
        lb_extra = max(min(tests[i]['duree'] for i in candidates_by_req[e]) for e in remaining)
        lb = cost + lb_extra
        entry['LB'] = lb
        if lb >= best_cost:
            entry['statut'] = 'Elague R2 (LB >= UB)'
            stats['R2'] += 1
            return

        # Choisir l'exigence ayant le moins de tests disponibles.
        req = min(remaining, key=lambda e: (len(candidates_by_req[e]), str(e)))
        candidates = sorted(candidates_by_req[req],
                            key=lambda i: (tests[i]['duree'] / max(1, len(tests[i]['couvre'] & remaining)), i))
        entry['statut'] = f'Branchement sur {req}'
        stats['developpes'] += 1

        # Partition des solutions : branche k prend le candidat k et interdit
        # les candidats precedents, afin d'eviter les doublons.
        excluded_prefix = set(forbidden)
        for i in candidates:
            visit(selected + [i], excluded_prefix.copy(),
                  covered | tests[i]['couvre'], cost + tests[i]['duree'],
                  parent=node_id, decision=f"Prendre {tests[i]['id']}")
            excluded_prefix.add(i)

    visit([], set(), set(), 0)
    return {
        'solution': best_solution,
        'cout': best_cost,
        'UB_initiale': initial_ub,
        'trace': trace,
        **stats,
    }
