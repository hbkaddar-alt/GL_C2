# test_chvatal.py
import unittest
try:
    # Import quand le dossier est utilisé comme package (P3 + P4)
    from .chvatal import chvatal, borne_superieure_initiale
    from .generateur import generer_instance, generer_realiste
except ImportError:
    # Import direct si le fichier est exécuté depuis p3_chvatal/
    from chvatal import chvatal, borne_superieure_initiale
    from generateur import generer_instance, generer_realiste


class TestChvatal(unittest.TestCase):

    def setUp(self):
        # Instance de l'énoncé (6 exigences, 7 tests) — section 3 du rapport
        self.exemple = {
            'U': ['E1', 'E2', 'E3', 'E4', 'E5', 'E6'],
            'tests': [
                {'id': 't1', 'duree': 2,  'couvre': {'E1', 'E6'}},
                {'id': 't2', 'duree': 1,  'couvre': {'E2'}},
                {'id': 't3', 'duree': 4,  'couvre': {'E2', 'E3'}},
                {'id': 't4', 'duree': 3,  'couvre': {'E3', 'E4'}},
                {'id': 't5', 'duree': 12, 'couvre': {'E1', 'E2', 'E3', 'E4'}},
                {'id': 't6', 'duree': 2,  'couvre': {'E1', 'E6'}},
                {'id': 't7', 'duree': 3,  'couvre': {'E4', 'E5'}},
            ]
        }

    def test_exemple_couverture_complete(self):
        X, cout = chvatal(self.exemple)
        couvertes = set().union(*(self.exemple['tests'][i]['couvre'] for i in X))
        self.assertEqual(couvertes, set(self.exemple['U']))

    def test_exemple_optimal(self):
        # Le rapport (section 3.1) indique optimum = 9
        X, cout = chvatal(self.exemple)
        self.assertEqual(cout, 9)

    def test_exemple_solution_attendue(self):
        # La trace du rapport (section 6.2) donne {t1, t2, t4, t7}
        X, cout = chvatal(self.exemple)
        ids = sorted(self.exemple['tests'][i]['id'] for i in X)
        self.assertEqual(ids, ['t1', 't2', 't4', 't7'])

    def test_borne_superieure_initiale(self):
        X, cout = borne_superieure_initiale(self.exemple)
        self.assertEqual(cout, 9)

    def test_instances_aleatoires(self):
        for (n, m) in [(5, 8), (8, 10), (10, 12)]:
            inst = generer_instance(n, m, seed=42)
            X, cout = chvatal(inst)
            couvertes = set().union(*(inst['tests'][i]['couvre'] for i in X))
            self.assertEqual(couvertes, set(inst['U']))
            self.assertGreater(cout, 0)

    def test_instance_realiste(self):
        inst = generer_realiste(20, 25, seed=7)
        X, cout = chvatal(inst)
        couvertes = set().union(*(inst['tests'][i]['couvre'] for i in X))
        self.assertEqual(couvertes, set(inst['U']))

    def test_instance_non_couvrable(self):
        inst = {'U': ['E1', 'E2'],
                'tests': [{'id': 't1', 'duree': 1, 'couvre': {'E1'}}]}
        with self.assertRaises(ValueError):
            chvatal(inst)


if __name__ == '__main__':
    unittest.main()