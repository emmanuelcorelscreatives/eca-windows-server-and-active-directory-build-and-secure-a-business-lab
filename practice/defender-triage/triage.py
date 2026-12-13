"""Evaluate supplied fictional sign-in evidence only; no collection or remediation."""
import argparse
from datetime import datetime
import json
from pathlib import Path

MAX_BYTES = 32768
HOST, DC, DOMAIN, ACCOUNT, DNS = ('DEF-CL', 'DEF-DC', 'defender.example.test', 'case.reader', '192.0.2.10')


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate key')
        result[key] = value
    return result


def timestamp(value):
    if not isinstance(value, str):
        raise ValueError('timestamp must be text')
    t = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if t.utcoffset() is None:
        raise ValueError('timestamp must include UTC offset')
    return t


def keys(obj, fields):
    if not isinstance(obj, dict) or set(obj) != set(fields.split()):
        raise ValueError('unexpected fields')


def evaluate(case):
    keys(case, 'fictional attempt events directory client')
    if case['fictional'] is not True:
        raise ValueError('fictional evidence only')
    a = case['attempt']; keys(a, 'at host domain account logon_type')
    if (a['host'], a['domain'], a['account'], a['logon_type']) != (HOST, DOMAIN, ACCOUNT, 2):
        raise ValueError('not this fictional exercise inventory')
    target = timestamp(a['at'])
    events = case['events']
    if not isinstance(events, list) or len(events) > 32:
        raise ValueError('expected at most 32 events')
    hits = []
    seen = set()
    for e in events:
        keys(e, 'record at host domain account logon_type id status substatus')
        delta = abs((timestamp(e['at']) - target).total_seconds())
        identity = (e['host'], e['record'])
        if type(e['record']) is not int or e['record'] <= 0 or identity in seen:
            raise ValueError('invalid or duplicate event record')
        seen.add(identity)
        if (delta <= 60 and e['id'] == 4625 and
            (e['host'], e['domain'], e['account'], e['logon_type']) == (HOST, DOMAIN, ACCOUNT, 2)):
            hits.append(e)
    d = case['directory']; keys(d, 'at host domain account enabled locked')
    c = case['client']; keys(c, 'at host domain dns_server srv_target discovery_dc offset_seconds effective_logon_right')
    for k in ('enabled', 'locked'):
        if d[k] is not None and type(d[k]) is not bool:
            raise ValueError('invalid directory boolean')
    if c['offset_seconds'] is not None and type(c['offset_seconds']) is not int:
        raise ValueError('offset must be integer seconds or null')
    if c['effective_logon_right'] not in ('ALLOW', 'DENY', None):
        raise ValueError('invalid effective logon right')
    dw = (d['host'], d['domain'], d['account']) == (DC, DOMAIN, ACCOUNT) and abs((timestamp(d['at'])-target).total_seconds()) <= 120
    cw = (c['host'], c['domain']) == (HOST, DOMAIN) and abs((timestamp(c['at'])-target).total_seconds()) <= 120
    hit = hits[0] if len(hits) == 1 else None
    event_codes = (hit['status'], hit['substatus']) if hit else ()
    disabled = event_codes in [('0xC000006E', '0xC0000072'), ('0xC0000072', '0x0')]
    restricted = event_codes in [('0xC000015B', '0x0'), ('0xC000006D', '0xC000015B')]
    account = ('SUPPORTED' if disabled and dw and d['enabled'] is False and d['locked'] is False else
               'LESS_SUPPORTED' if restricted and dw and d['enabled'] is True and d['locked'] is False else 'UNRESOLVED')
    policy = ('SUPPORTED' if restricted and cw and c['effective_logon_right'] == 'DENY' else
              'LESS_SUPPORTED' if disabled and cw and c['effective_logon_right'] == 'ALLOW' else 'UNRESOLVED')
    dns = ('LESS_SUPPORTED' if cw and (c['dns_server'], c['srv_target'], c['discovery_dc']) == (DNS, f'{DC.lower()}.{DOMAIN}', DC) else 'UNRESOLVED')
    time = ('LESS_SUPPORTED' if cw and c['offset_seconds'] is not None and abs(c['offset_seconds']) <= 30 else 'UNRESOLVED')
    return {'fictional': True, 'correlated_records': sorted(e['record'] for e in hits),
            'account':account, 'dns':dns, 'time':time, 'policy':policy,
            'lead': 'ACCOUNT_DISABLED' if account == 'SUPPORTED' else 'LOGON_RIGHT' if policy == 'SUPPORTED' else 'UNRESOLVED',
            'retest':'NOT_PERFORMED'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('case')
    args = p.parse_args()
    try:
        with Path(args.case).open('rb') as stream:
            raw = stream.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError('input exceeds 32 KiB')
        result = evaluate(json.loads(raw, object_pairs_hook=unique))
    except (OSError, ValueError, RecursionError, OverflowError, TypeError) as exc:
        p.exit(2, f'Invalid fictional case: {exc}\n')
    print(json.dumps(result, indent=2))
    return 0 if result['lead'] != 'UNRESOLVED' else 1


if __name__ == '__main__':
    raise SystemExit(main())
