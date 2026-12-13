"""Review synthetic JSON only. No Windows calls, network, writes or remediation."""
import argparse
import json
from pathlib import Path

MAX_BYTES = 65536
BASELINE_KEYS = {'computer', 'domain', 'dns_ipv4', 'firewall_enabled', 'rdp_enabled', 'business_shares'}
RECOVERY_KEYS = {'guid', 'sid', 'parent', 'enabled', 'groups'}
FUNCTIONAL_KEYS = {'directory_health', 'dns_discovery', 'fresh_sign_in', 'permitted_read', 'prohibited_denied'}


def exact_keys(value, keys, label):
    if not isinstance(value, dict) or set(value) != keys:
        raise ValueError(f'{label}: expected keys {sorted(keys)}')


def state(value, keys, label):
    exact_keys(value, keys, label)
    for key, item in value.items():
        if key in {'firewall_enabled', 'rdp_enabled', 'enabled'}:
            if type(item) is not bool:
                raise ValueError(f'{label}.{key}: boolean required')
        elif key in {'dns_ipv4', 'business_shares', 'groups'}:
            if not isinstance(item, list) or any(not isinstance(x, str) or not x.strip() for x in item):
                raise ValueError(f'{label}.{key}: string list required')
            if len(item) != len(set(item)):
                raise ValueError(f'{label}.{key}: duplicates')
        elif not isinstance(item, str) or not item.strip():
            raise ValueError(f'{label}.{key}: nonempty string required')


def review(data):
    exact_keys(data, {'synthetic', 'baseline', 'observation', 'recovery'}, 'case')
    if data['synthetic'] is not True:
        raise ValueError('Only explicitly synthetic cases are supported')
    state(data['baseline'], BASELINE_KEYS, 'baseline')
    obs = data['observation']
    exact_keys(obs, {'state', 'collected_at', 'evidence'}, 'observation')
    state(obs['state'], BASELINE_KEYS, 'observation.state')
    rec = data['recovery']
    exact_keys(rec, {'input', 'recycle_bin_enabled_before', 'deleted_guid', 'is_deleted',
                     'before', 'after', 'collected_at', 'evidence', 'functional'}, 'recovery')
    if rec['input'] != 'recycle_bin':
        raise ValueError('This model covers Recycle Bin only, not backup/forest recovery')
    for k in ('recycle_bin_enabled_before', 'is_deleted'):
        if type(rec[k]) is not bool:
            raise ValueError(f'recovery.{k}: boolean required')
    if not isinstance(rec['deleted_guid'], str) or not rec['deleted_guid'].strip():
        raise ValueError('deleted_guid required')
    state(rec['before'], RECOVERY_KEYS, 'recovery.before')
    state(rec['after'], RECOVERY_KEYS, 'recovery.after')
    exact_keys(rec['functional'], FUNCTIONAL_KEYS, 'functional')
    rows = []

    def evidence_present(record):
        # References are labels in the exercise, never filesystem paths to open.
        for key in ('collected_at', 'evidence'):
            if not isinstance(record[key], str):
                raise ValueError(f'{key}: string required')
        return bool(record['collected_at'].strip() and record['evidence'].strip())

    def add(name, matches, supported):
        rows.append({'check': name, 'status': 'NOT_TESTED' if not supported else 'MATCH' if matches else 'DIFFERENCE'})

    supported = evidence_present(obs)
    for key in sorted(BASELINE_KEYS):
        before, after = data['baseline'][key], obs['state'][key]
        # DNS order matters; share/group ordering does not.
        add('baseline.' + key, set(before) == set(after) if key == 'business_shares' else before == after, supported)
    supported = evidence_present(rec)
    add('recovery.prior_enablement', rec['recycle_bin_enabled_before'], supported)
    add('recovery.deleted_identity', rec['deleted_guid'] == rec['before']['guid'] and rec['is_deleted'], supported)
    for key in sorted(RECOVERY_KEYS):
        before, after = rec['before'][key], rec['after'][key]
        add('recovery.' + key, set(before) == set(after) if key == 'groups' else before == after, supported)
    for key, item in sorted(rec['functional'].items()):
        exact_keys(item, {'result', 'evidence', 'collected_at'}, 'functional.' + key)
        if item['result'] not in ('PASS', 'FAIL', 'NOT_TESTED'):
            raise ValueError('functional result must be PASS, FAIL or NOT_TESTED')
        add('functional.' + key, item['result'] == 'PASS', evidence_present(item) and item['result'] != 'NOT_TESTED')
    statuses = {row['status'] for row in rows}
    return {'synthetic': True, 'conclusion': 'DIFFERENCES' if 'DIFFERENCE' in statuses else
            'INCOMPLETE' if 'NOT_TESTED' in statuses else 'MATCHES_RECORDED_EXPECTATIONS',
            'checks': rows, 'limit': 'Synthetic comparison only; no Windows execution, evidence authenticity or system-state restore established.'}


def load(path):
    with Path(path).open('rb') as stream:
        raw = stream.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError('Case exceeds 64 KiB limit')
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError('Duplicate JSON key: ' + key)
            result[key] = value
        return result
    return json.loads(raw, object_pairs_hook=unique)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('case')
    args = parser.parse_args()
    try:
        report = review(load(args.case))
    except (ValueError, OSError, RecursionError) as exc:
        parser.exit(2, f'Invalid offline case: {exc}\n')
    print(json.dumps(report, indent=2))
    return 0 if report['conclusion'] == 'MATCHES_RECORDED_EXPECTATIONS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
