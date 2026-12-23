import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from proofcheck import check_upper, permute_word, valid_code

class UpperTests(unittest.TestCase):
    def test_triangle_fractional_cover(self):
        cert={'cliques':[[0,1],[1,2],[0,2]],'tree':{'denominator':2,'cover':[[0,1],[1,1],[2,1]]}}
        self.assertEqual(check_upper([6,5,3],cert,1),1)
    def test_missing_vertex_rejected(self):
        with self.assertRaises(ValueError):
            check_upper([0,0],{'cliques':[[0]],'tree':{'denominator':1,'cover':[[0,1]]}},1)
    def test_nonclique_rejected(self):
        with self.assertRaises(ValueError):
            check_upper([0,0],{'cliques':[[0,1]],'tree':{'denominator':1,'cover':[[0,1]]}},1)
    def test_underweight_cover_rejected(self):
        with self.assertRaises(ValueError):
            check_upper([2,1],{'cliques':[[0,1]],'tree':{'denominator':2,'cover':[[0,1]]}},1)
    def test_false_bound_rejected(self):
        with self.assertRaises(ValueError):
            check_upper([0,0],{'cliques':[[0],[1]],'tree':{'denominator':1,'cover':[[0,1],[1,1]]}},1)
    def test_branch_accounts_for_selected_vertex(self):
        leaf={'denominator':1,'cover':[]}
        cert={'cliques':[], 'tree':{'vertex':0,'exclude':leaf,'include':leaf}}
        self.assertEqual(check_upper([0],cert,1),1)
        with self.assertRaises(ValueError):check_upper([0],cert,0)
    def test_duplicate_branch_rejected(self):
        leaf={'denominator':1,'cover':[]}
        tree={'vertex':0,'exclude':{'vertex':0,'exclude':leaf,'include':leaf},'include':leaf}
        with self.assertRaises(ValueError):check_upper([0],{'cliques':[],'tree':tree},1)
    def test_code_violations(self):
        self.assertTrue(valid_code([3,12],4,2,4))
        self.assertFalse(valid_code([3,3],4,2,4))
        self.assertFalse(valid_code([3,5],4,2,4))
        self.assertFalse(valid_code([3,28],4,2,4))
    def test_permutation_convention(self):
        self.assertEqual(permute_word(1,[1,2,0]),2)
        self.assertEqual(permute_word(5,[1,2,0]),3)

if __name__=='__main__':unittest.main()
