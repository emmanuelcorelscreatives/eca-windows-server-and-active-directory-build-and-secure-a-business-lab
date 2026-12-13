import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
LAB = ROOT / 'practice/offline-ad'
spec = importlib.util.spec_from_file_location('ad_review', LAB / 'review.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class OfflineAD(unittest.TestCase):
    def setUp(self):
        self.case = m.load(LAB / 'fixtures/matched.json')

    def test_matching_synthetic(self):
        r = m.review(self.case)
        self.assertEqual(r['conclusion'], 'MATCHES_RECORDED_EXPECTATIONS')
        self.assertEqual(len(r['checks']), 18)
        self.assertIn('no Windows execution', r['limit'])

    def test_challenge_exact_results(self):
        r = m.review(m.load(LAB / 'fixtures/challenge.json'))
        self.assertEqual(r['conclusion'], 'DIFFERENCES')
        self.assertEqual([x['check'] for x in r['checks'] if x['status']=='DIFFERENCE'],
                         ['baseline.dns_ipv4','baseline.firewall_enabled','recovery.groups','recovery.sid','functional.prohibited_denied'])
        self.assertEqual([x['check'] for x in r['checks'] if x['status']=='NOT_TESTED'], ['functional.fresh_sign_in'])

    def test_missing_evidence_not_match(self):
        r=m.review(m.load(LAB / 'fixtures/missing-evidence.json'))
        self.assertEqual(r['conclusion'], 'INCOMPLETE')
        self.assertEqual(sum(x['status']=='NOT_TESTED' for x in r['checks']), 13)

    def test_missing_timestamp(self):
        self.case['observation']['collected_at']=' '
        self.assertEqual(m.review(self.case)['conclusion'],'INCOMPLETE')

    def test_not_synthetic_rejected(self):
        self.case['synthetic']=False
        with self.assertRaises(ValueError): m.review(self.case)

    def test_bad_boolean_rejected(self):
        self.case['observation']['state']['firewall_enabled']='True'
        with self.assertRaises(ValueError): m.review(self.case)

    def test_duplicate_shares_rejected(self):
        self.case['baseline']['business_shares']=['Finance','Finance']
        with self.assertRaises(ValueError): m.review(self.case)

    def test_missing_keys_rejected(self):
        del self.case['recovery']['before']['sid']
        with self.assertRaises(ValueError): m.review(self.case)

    def test_backup_not_claimed(self):
        self.case['recovery']['input']='system_state'
        with self.assertRaises(ValueError): m.review(self.case)

    def test_wrong_deleted_guid(self):
        self.case['recovery']['deleted_guid']='other-fixture'
        r=m.review(self.case)
        self.assertIn({'check':'recovery.deleted_identity','status':'DIFFERENCE'},r['checks'])

    def test_prior_enablement_required(self):
        self.case['recovery']['recycle_bin_enabled_before']=False
        self.assertEqual(m.review(self.case)['conclusion'],'DIFFERENCES')

    def test_groups_are_sets(self):
        self.case['recovery']['before']['groups']=['A','B']
        self.case['recovery']['after']['groups']=['B','A']
        self.assertEqual(m.review(self.case)['conclusion'],'MATCHES_RECORDED_EXPECTATIONS')

    def test_no_functional_result_without_evidence(self):
        self.case['recovery']['functional']['permitted_read']['evidence']=''
        self.assertEqual(m.review(self.case)['conclusion'],'INCOMPLETE')

    def test_duplicate_json_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'case.json'; p.write_text('{"synthetic":true,"synthetic":false}')
            with self.assertRaises(ValueError): m.load(p)

    def test_bounded_input(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'case.json'; p.write_text(' '*65537)
            with self.assertRaises(ValueError): m.load(p)

    def test_cli_exit_codes_and_no_fixture_mutation(self):
        for name,code in [('matched',0),('challenge',1),('missing-evidence',1)]:
            p=LAB/'fixtures'/f'{name}.json'; before=p.read_bytes()
            result=subprocess.run([sys.executable,str(LAB/'review.py'),str(p)],capture_output=True,timeout=5)
            self.assertEqual(result.returncode,code,result.stderr)
            self.assertTrue(json.loads(result.stdout)['synthetic'])
            self.assertEqual(p.read_bytes(),before)

if __name__ == '__main__': unittest.main()
