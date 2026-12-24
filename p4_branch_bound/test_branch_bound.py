import unittest
from p3_chvatal.generateur import generer_instance
from p4_branch_bound.branch_bound import branch_and_bound

EXEMPLE = {'U': ['E1', 'E2', 'E3', 'E4', 'E5', 'E6'], 'tests': [
    {'id': f't{i}', 'duree': d, 'couvre': set(c)} for i, (d, c) in enumerate([
        (2, ['E1', 'E6']), (1, ['E2']), (4, ['E2', 'E3']), (3, ['E3', 'E4']),
        (12, ['E1', 'E2', 'E3', 'E4']), (2, ['E1', 'E6']), (3, ['E4', 'E5'])], 1)]}


def force_brute(inst):
    meilleur = float('inf')
    for masque in range(1 << len(inst['tests'])):
        choisis = [t for i, t in enumerate(inst['tests']) if masque >> i & 1]
        if set().union(*(t['couvre'] for t in choisis)) >= set(inst['U']):
            meilleur = min(meilleur, sum(t['duree'] for t in choisis))
    return meilleur


class TestBranchBound(unittest.TestCase):
    def test_exemple_avec_chvatal(self):
        r = branch_and_bound(EXEMPLE)
        self.assertEqual((r['cout'], r['UB_initiale']), (9, 9))

    def test_exemple_sans_chvatal(self):
        self.assertEqual(branch_and_bound(EXEMPLE, utiliser_chvatal=False)['cout'], 9)

    def test_non_couvrable(self):
        with self.assertRaises(ValueError):
            branch_and_bound({'U': ['E1', 'E2'], 'tests': [{'id': 't1', 'duree': 1, 'couvre': {'E1'}}]})

    def test_contre_force_brute(self):
        for graine in range(100):
            inst = generer_instance(10, 12, seed=graine)
            attendu = force_brute(inst)
            self.assertEqual(branch_and_bound(inst)['cout'], attendu, graine)
            self.assertEqual(branch_and_bound(inst, False)['cout'], attendu, graine)


if __name__ == '__main__':
    unittest.main()
