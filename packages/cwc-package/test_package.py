"""Adversarial package checks; regenerate the changed hash to test semantics too."""
import hashlib
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from proofcheck import verify_package
ROOT=Path(__file__).resolve().parent

class PackageTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)/'package'
        shutil.copytree(ROOT,self.root,ignore=shutil.ignore_patterns('__pycache__','generated-certificates'))
    def tearDown(self):self.temp.cleanup()
    def update_hash(self,name):
        path=self.root/'manifest.json';manifest=json.loads(path.read_text())
        manifest['sha256'][name]=hashlib.sha256((self.root/name).read_bytes()).hexdigest()
        path.write_text(json.dumps(manifest))
    def test_delivered_package(self):
        result=verify_package(self.root)
        self.assertEqual(result['completion_witness'],646)
        self.assertEqual(result['candidate_completeness'],'NOT RECOMPUTED (quick mode)')
    def test_checksum_change(self):
        path=self.root/'data/completion646.hex';path.write_bytes(path.read_bytes()+b'\n')
        with self.assertRaisesRegex(ValueError,'Checksum mismatch'):verify_package(self.root)
    def test_missing_candidate_after_rehash(self):
        name='data/candidates240.hex';path=self.root/name
        path.write_text('\n'.join(path.read_text().splitlines()[:-1])+'\n');self.update_hash(name)
        with self.assertRaises(ValueError):verify_package(self.root)
    def test_identity_permutation_after_rehash(self):
        name='definition.json';path=self.root/name;data=json.loads(path.read_text())
        data['permutation']=list(range(32));path.write_text(json.dumps(data));self.update_hash(name)
        with self.assertRaisesRegex(ValueError,'order five'):verify_package(self.root)
    def test_false_upper_bound_after_rehash(self):
        name='certificates/extension99.json';path=self.root/name;data=json.loads(path.read_text())
        data['tree']={'denominator':1,'cover':[]};path.write_text(json.dumps(data));self.update_hash(name)
        with self.assertRaisesRegex(ValueError,'not fully covered'):verify_package(self.root)
    def test_duplicate_witness_after_rehash(self):
        name='data/completion642.hex';path=self.root/name;lines=path.read_text().splitlines()
        lines[-1]=lines[-2];path.write_text('\n'.join(lines)+'\n');self.update_hash(name)
        with self.assertRaisesRegex(ValueError,'completion witness'):verify_package(self.root)

if __name__=='__main__':unittest.main()
