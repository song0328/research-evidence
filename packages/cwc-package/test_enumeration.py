import sys,itertools,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from enumerate_candidates import enumerate_all
class EnumerationTests(unittest.TestCase):
 def test_complete_small_space(self):
  result=enumerate_all([3],6,2,4,10)
  expected=sorted(sum(1<<i for i in c) for c in itertools.combinations(range(6),2) if not set(c)&{0,1})
  self.assertTrue(result['complete']);self.assertEqual(result['visited'],15);self.assertEqual(result['candidates'],expected)
 def test_timeout_is_not_success(self):
  result=enumerate_all([3],6,2,4,0)
  self.assertFalse(result['complete']);self.assertEqual(result['visited'],0)
 def test_last_mask_and_entire_space(self):
  result=enumerate_all([],8,3,4,10)
  self.assertTrue(result['complete']);self.assertEqual(result['visited'],56);self.assertEqual(len(result['candidates']),56);self.assertEqual(result['candidates'][-1],224)
unittest.main()
