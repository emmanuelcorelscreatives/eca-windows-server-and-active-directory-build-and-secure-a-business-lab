import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

LAB = Path(__file__).resolve().parents[1] / 'practice/defender-triage'
spec = importlib.util.spec_from_file_location('triage', LAB/'triage.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def load(name='guided-account'):
    return json.loads((LAB/'fixtures'/f'{name}.json').read_text())


class DefenderTriage(unittest.TestCase):
    def test_full_expected_reports_and_read_only_cli(self):
        expectations = [
            ('guided-account',0,[901],['SUPPORTED','LESS_SUPPORTED','LESS_SUPPORTED','LESS_SUPPORTED'],'ACCOUNT_DISABLED'),
            ('challenge-policy',0,[902],['LESS_SUPPORTED','LESS_SUPPORTED','LESS_SUPPORTED','SUPPORTED'],'LOGON_RIGHT'),
            ('incomplete',1,[],['UNRESOLVED']*4,'UNRESOLVED'),
        ]
        for name, code, records, judgments, lead in expectations:
            with self.subTest(case=name):
                p = LAB/'fixtures'/f'{name}.json'; before=p.read_bytes()
                result = subprocess.run([sys.executable,str(LAB/'triage.py'),str(p)],capture_output=True,timeout=5)
                self.assertEqual(result.returncode,code,result.stderr)
                expected=dict(zip(('account','dns','time','policy'),judgments))
                self.assertEqual(json.loads(result.stdout),dict(expected,fictional=True,correlated_records=records,lead=lead,retest='NOT_PERFORMED'))
                self.assertEqual(p.read_bytes(),before)

    def test_ambiguous_matching_events(self):
        c=load();c['events'].append(dict(c['events'][-1],record=999))
        self.assertEqual(m.evaluate(c)['lead'],'UNRESOLVED')

    def test_wrong_domain_and_type_are_distractors(self):
        for change in ({'domain':'other.example.test'},{'logon_type':3}):
            c=load();c['events'][-1].update(change)
            self.assertEqual(m.evaluate(c)['correlated_records'],[])

    def test_stale_or_conflicting_directory_state(self):
        for change in ({'at':'2026-12-10T10:20:00Z'},{'enabled':True},{'locked':True},{'host':'DEF-CL'}):
            c=load();c['directory'].update(change)
            self.assertEqual(m.evaluate(c)['account'],'UNRESOLVED')

    def test_policy_requires_corroboration(self):
        c=load('challenge-policy');c['client']['effective_logon_right']='ALLOW'
        self.assertEqual(m.evaluate(c)['lead'],'UNRESOLVED')

    def test_dns_and_time_are_not_health_claims_without_evidence(self):
        c=load();c['client'].update(offset_seconds=None,srv_target=None)
        result=m.evaluate(c)
        self.assertEqual((result['dns'],result['time']),('UNRESOLVED','UNRESOLVED'))

    def test_naive_timestamp_rejected(self):
        c=load();c['events'][-1]['at']='2026-12-10T10:15:00'
        with self.assertRaises(ValueError): m.evaluate(c)

    def test_fictional_only(self):
        c=load();c['fictional']=False
        with self.assertRaises(ValueError): m.evaluate(c)
        c=load();c['attempt']['host']='OTHER'
        with self.assertRaises(ValueError): m.evaluate(c)

    def test_duplicate_and_oversized_inputs(self):
        # Test scratch stays in the course-private directory, not the system temp area.
        with tempfile.TemporaryDirectory(dir=LAB.parents[2]) as scratch:
            p=Path(scratch)/'invalid.json'
            for raw in ('{"fictional":true,"fictional":false}', ' '*32769):
                p.write_text(raw)
                r=subprocess.run([sys.executable,str(LAB/'triage.py'),str(p)],capture_output=True,timeout=5)
                self.assertEqual(r.returncode,2,r.stderr)
