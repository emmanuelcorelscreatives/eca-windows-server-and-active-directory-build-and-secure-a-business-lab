# Offline defender triage: baseline and failed sign-in

Lessons **34–37**: correlate evidence, compare the baseline, investigate one guided case, then differentiate an independent changed case. Everything is fiction: `DEF-CL`, `DEF-DC`, `defender.example.test`, `case.reader` and documentation address `192.0.2.10`. Do not resolve these names, collect OS logs, attempt sign-in, use real data, run the Windows handouts or change anything. No simulator, Windows, VM, account, package install or network is required.

## Setup and learner task

From the course repository root, open each `practice/defender-triage/fixtures/*.json` as text. Optionally run the checker with Python 3 (standard library only):

```sh
python3 practice/defender-triage/triage.py practice/defender-triage/fixtures/guided-account.json
python3 practice/defender-triage/triage.py practice/defender-triage/fixtures/challenge-policy.json
python3 practice/defender-triage/triage.py practice/defender-triage/fixtures/incomplete.json
python3 -B -m unittest discover -s tests -v
```

1. **Timeline (34):** Normalize times with their offsets. For this exercise, correlate a client event 4625 within ±60 seconds only when host, domain, account and interactive logon type 2 all match. Record the record number and why each distractor does not match. Multiple matches are ambiguous, not proof; lack of a match is not proof of an absent failure.
2. **Baseline (35):** The planned DNS is `192.0.2.10`, SRV target `def-dc.defender.example.test`, controller `DEF-DC`, measured clock offset within ±30 seconds (a fixture tolerance, **not** a Windows/Kerberos default), and approved interactive sign-in allowed for the case account. Treat client/directory observations more than ±120 seconds away or from another identity/host as out of scope. `null` means not measured, not zero or healthy.
3. **Guided investigation (36):** For each of account, DNS, time, policy write `SUPPORTED`, `LESS_SUPPORTED`, or `UNRESOLVED` with the exact row(s) or missing signal. Separate event code interpretation from corroborating observed state. Do not infer that a missing event or a successful DNS probe proves authentication.
4. **Changed case (37):** Repeat without carrying over the guided diagnosis. Explain the lead and what a responder would need before requesting any approved correction. For the incomplete case, state the minimum missing evidence, not a guessed fix.
5. Submit a short evidence table: case, normalized time, record IDs, hypothesis, evidence, limitation, and proposed verification. Retest in all three cases is **NOT_PERFORMED**. A proposal never authorizes an account or policy change; report whether the observed deny was intended before suggesting any correction.

## Expected results — open after completing the table

| Case | Qualified event | Account | DNS | Time | Policy | Lead / exit |
| --- | --- | --- | --- | --- | --- | --- |
| `guided-account` | 901 | SUPPORTED | LESS_SUPPORTED | LESS_SUPPORTED | LESS_SUPPORTED | ACCOUNT_DISABLED / 0 |
| `challenge-policy` | 902 | LESS_SUPPORTED | LESS_SUPPORTED | LESS_SUPPORTED | SUPPORTED | LOGON_RIGHT / 0 |
| `incomplete` | none | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED / 1 |

- **Guided:** 898 is outside the window, 899 is the wrong host, and 900 is the wrong account. 901 has the disabled-account substatus `0xC0000072`, corroborated by `enabled: false` on the fictional DC. `11:15:25+01:00` is `10:15:25Z`; DNS/discovery match, the offset is −4 seconds, and effective interactive sign-in is otherwise allowed. Verify with the identity owner whether disabling is expected; an unexpected disable would require separate authorized review, not automatic reversal.
- **Changed:** 902 reports `0xC000015B` (logon type not granted). The account is enabled and not locked; effective policy records `DENY`. Request the scope and policy decision evidence; do not remove a deny, weaken policy, or add privileges as a diagnostic shortcut. Any future authorized retest would need a fresh, matching observation and confirmation that other access stays unchanged.
- **Incomplete:** All events are distractors; the directory snapshot is stale, discovery and measured offset are missing, and effective policy was not collected. Request an attributable client failure event or document the collection gap, a fresh directory result, discovery, offset, and effective policy. No lead or retest can be claimed.

The checker is a small rubric for these fixtures, **not** general event analysis. It opens only the explicit case file (≤32 KiB, ≤32 events); prints classifications; does not verify evidence provenance, calculate Windows rights, change files or connect to anything. Exit `0` means the fixture supports a lead, `1` means unresolved, `2` means invalid input. No outcome is proof of a live incident, actual sign-in, or recovery.
