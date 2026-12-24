import os
import sys
import time
import tracemalloc
import csv
import platform
import matplotlib.pyplot as plt

# Ajouter la racine projet_GL_C2 au path pour importer P3 et P4
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from p3_chvatal.chvatal import chvatal
from p3_chvatal.generateur import (
    generer_instance,
    generer_realiste,
    PETITES,
    MOYENNES,
    GRANDES,
)
from p4_branch_bound import branch_and_bound

# ==============================================================================
# 1. INSTANCE DE L'ÉNONCÉ (Format exact de P3 : 'U', 'tests' avec 'duree', 'couvre')
# ==============================================================================
INSTANCE_ENONCE = {
    "U": ["E1", "E2", "E3", "E4", "E5", "E6"],
    "tests": [
        {"id": "t1", "duree": 2,  "couvre": {"E1", "E6"}},
        {"id": "t2", "duree": 1,  "couvre": {"E2"}},
        {"id": "t3", "duree": 4,  "couvre": {"E2", "E3"}},
        {"id": "t4", "duree": 3,  "couvre": {"E3", "E4"}},
        {"id": "t5", "duree": 12, "couvre": {"E1", "E2", "E3", "E4"}},
        {"id": "t6", "duree": 2,  "couvre": {"E1", "E6"}},
        {"id": "t7", "duree": 3,  "couvre": {"E4", "E5"}},
    ],
}

# ==============================================================================
# 2. VÉRIFICATEUR DE SOLUTION COMMUN (Compatible P3 indices & P4 indices/ids)
# ==============================================================================
def verifier_solution(instance, solution_X, cout_annonce):
    U = set(instance["U"])
    tests = instance["tests"]
    id_to_test = {t["id"]: t for t in tests}

    couverture = set()
    cout_reel = 0

    for item in solution_X:
        if isinstance(item, int):
            if item < 0 or item >= len(tests):
                return False, f"Indice invalide : {item}"
            t = tests[item]
        else:
            if item not in id_to_test:
                return False, f"ID test invalide : {item}"
            t = id_to_test[item]
        couverture |= set(t["couvre"])
        cout_reel += t["duree"]

    if couverture != U:
        return False, f"Couverture incomplète, manque : {U - couverture}"
    if abs(cout_reel - cout_annonce) > 1e-6:
        return False, f"Coût annoncé ({cout_annonce}) != coût réel ({cout_reel})"
    return True, "Valide"

# ==============================================================================
# 3. MESURES (temps SANS tracemalloc, mémoire dans une exécution séparée)
# ==============================================================================
def mesurer(func, *args, repetitions=3, **kwargs):
    temps = []
    res = None
    for _ in range(repetitions):
        t0 = time.perf_counter()
        res = func(*args, **kwargs)
        temps.append((time.perf_counter() - t0) * 1000.0)
        if temps[-1] > 10000:  # exécution longue : une seule mesure
            break
    tracemalloc.start()
    func(*args, **kwargs)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return res, sum(temps) / len(temps), peak / 1024.0

# ==============================================================================
# 4. CAMPAGNE EXPÉRIMENTALE P5 (même machine, mêmes instances)
# ==============================================================================
def construire_batterie():
    batterie = [("Enonce_7x6", "Reference", INSTANCE_ENONCE)]
    seed = 10
    for (n, m) in PETITES:
        batterie.append((f"Petite_{n}x{m}", "Petite", generer_instance(n, m, seed=seed)))
        seed += 1
    batterie.append(("Realiste_12x15", "Petite_Realiste", generer_realiste(12, 15, seed=seed)))
    seed += 1
    for categorie, tailles in (("Moyenne", MOYENNES[:2]), ("Grande", GRANDES[:2])):
        for (n, m) in tailles:
            batterie.append((f"{categorie}_{n}x{m}", categorie, generer_instance(n, m, seed=seed)))
            seed += 1
    return batterie


def executer(nom, cat, inst):
    (X_chv, cout_chv), t_chv, mem_chv = mesurer(chvatal, inst)
    ok, msg = verifier_solution(inst, X_chv, cout_chv)
    assert ok, f"Erreur Chvátal sur {nom}: {msg}"

    res, t_bb, mem_bb = mesurer(branch_and_bound, inst, utiliser_chvatal=True)
    ok, msg = verifier_solution(inst, res["solution"], res["cout"])
    assert ok, f"Erreur B&B sur {nom}: {msg}"
    opt = res["cout"]
    assert cout_chv >= opt - 1e-6, f"Incohérence sur {nom}: Chvátal ({cout_chv}) < OPT ({opt})"

    return {
        "Instance": nom, "Categorie": cat,
        "n_tests": len(inst["tests"]), "m_exigences": len(inst["U"]),
        "OPT_BB": opt, "Cout_Chvatal": cout_chv,
        "Ecart_pct": round((cout_chv - opt) / opt * 100.0, 2),
        "Temps_Chvatal_ms": round(t_chv, 3), "Temps_BB_ms": round(t_bb, 3),
        "Mem_Chvatal_Ko": round(mem_chv, 2), "Mem_BB_Ko": round(mem_bb, 2),
        "Noeuds_BB": res["visites"], "Developpes_BB": res["developpes"],
        "Elagues_R1": res["R1"], "Elagues_R2": res["R2"],
    }


def exporter(resultats):
    out_dir = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(out_dir, "resultats_p5.csv"), "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=resultats[0].keys(), delimiter=";")
        writer.writeheader()
        writer.writerows(resultats)

    noms = [r["Instance"] for r in resultats]

    def finir(fichier, titre, ylabel):
        plt.title(titre)
        plt.ylabel(ylabel)
        plt.xticks(rotation=25, ha="right")
        plt.grid(True, linestyle="--", alpha=0.6)
        plt.tight_layout()
        plt.savefig(os.path.join(out_dir, fichier), dpi=200)
        plt.close()

    for fichier, titre, ylabel, c1, c2 in (
        ("courbe_temps_p5.png", "Temps d'exécution : Chvátal (P3) et B&B (P4)", "Temps (ms, échelle log)",
         "Temps_Chvatal_ms", "Temps_BB_ms"),
        ("courbe_memoire_p5.png", "Pic mémoire : Chvátal (P3) et B&B (P4)", "Pic (Ko, échelle log)",
         "Mem_Chvatal_Ko", "Mem_BB_Ko"),
    ):
        plt.figure(figsize=(8, 4.5))
        plt.plot(noms, [r[c1] for r in resultats], marker="o", label="Chvátal (P3)")
        plt.plot(noms, [r[c2] for r in resultats], marker="s", label="Branch & Bound (P4)")
        plt.yscale("log")
        plt.legend()
        finir(fichier, titre, ylabel)

    plt.figure(figsize=(8, 4.5))
    plt.bar(noms, [r["Ecart_pct"] for r in resultats], color="#2b5c8f")
    finir("courbe_ecart_p5.png", "Écart de Chvátal à l'optimum", "Écart relatif (%)")

    plt.figure(figsize=(8, 4.5))
    plt.plot(noms, [r["Noeuds_BB"] for r in resultats], marker="s", color="#c0504d")
    plt.yscale("log")
    finir("courbe_noeuds_p5.png", "Nœuds visités par B&B", "Nœuds (échelle log)")


def lancer_experiences():
    print(f"=== P5 : GL_C2 ({platform.system()} {platform.release()} | Python {platform.python_version()}) ===")
    resultats = []
    for nom, cat, inst in construire_batterie():
        r = executer(nom, cat, inst)
        resultats.append(r)
        print(r, flush=True)
    exporter(resultats)


if __name__ == "__main__":
    lancer_experiences()
