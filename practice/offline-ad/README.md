# Windows AD: safe setup, baseline review and recovery practice

Use the offline exercise first: it requires **Python 3 only**, with no modules to install, no credentials and no VM. The Windows handouts describe actions for a separately authorized, disposable training lab. Keep command sessions and evidence on that lab's approved consoles and storage; never point them at your host's production network or directory.

## Inventory reconciliation comes first

The earlier local repair incorrectly labeled lesson 12 as a direct continuation of lesson 6's literal inventory and changed its saved examples. That claim is withdrawn. [Saved-lesson inventory reconciliation](../INVENTORY-RECONCILIATION.md) records all 49 saved lessons and their original slots. Lesson 6 uses LAB-PRIVATE / 10.50.10.0/24 / LAB-DC1 / LAB-CL1; saved lesson 12 uses DC1 / CLIENT1 / 10.50.0.10 / 10.50.0.20 / corp.example.com. Restoring the saved lesson values is a documentation correction, **not** a direction to change systems. Keep the safety gates and stop on unexplained inventory differences.

The JSON examples below are a separate fictional inventory, not saved lesson output or proof of Windows execution. For the lessons 34–37 defender cluster, use the [offline triage lab](../defender-triage/README.md).

## Baseline review (lesson 35)

Put the approved plan and actual, timestamped observations side by side. Keep the route/adapter and DNS evidence for the active lab interface, the active firewall profile, local and policy RDP settings, direct local-administrator inventory, and non-special share paths and rights. A share name alone does not establish SMB or NTFS rights; compare the two layers and retain separate permitted and prohibited client tests. If the prohibited test returns an unreachable server or missing file, do not mark it as a valid denial. The offline exercise models only a subset of this review. A corrective proposal is not an applied change, and an applied change is not a retest.

## Recovery decision gates

1. Decide what failed: named object, controller, files, or forest. For one deleted object with a trustworthy healthy directory and Recycle Bin enabled **before** deletion, use the recorded GUID to establish that the exact object is still restorable. An object name is not an identity. Verify the approved parent before any restore. A preview is not a restore.
2. System-state recovery is a separate exercise. Before changing boot settings, verify isolation, target identity and original installation, actual controller topology, the trusted AD-aware backup and its exact version/contents and supported age, approved SYSVOL authority, and tested access to console/DSRM through a protected process. Do not copy backup version placeholders into commands or use a VM checkpoint as evidence of AD recovery. If topology, SYSVOL authority, or the backup cannot be verified, stop; use a reviewed plan for that actual case.
3. Keep the approved boot-failure procedure accessible outside the VM. If recovery fails, preserve the error and escalate through that procedure; do not repeatedly reboot or improvise boot changes. Never reconnect an isolated restored controller to another network or controller as part of this exercise.
4. Verify identity and directory health, then scope independent DNS, fresh client sign-in, allowed and prohibited file-access tests. A disabled fixture (lesson 42) must remain disabled and does **not** prove interactive sign-in. One controller means replication is **not applicable**, not passed. A Recycle Bin success proves neither backup coverage nor offline DC recovery.

## Offline exercise and solution

From the repository root, using synthetic data only:

```sh
python3 practice/offline-ad/review.py practice/offline-ad/fixtures/challenge.json
python3 practice/offline-ad/review.py practice/offline-ad/fixtures/matched.json
python3 practice/offline-ad/review.py practice/offline-ad/fixtures/missing-evidence.json
python3 -B -m unittest discover -s tests -v
```

The reviewer reads at most 64 KiB of case JSON and prints a report. It does not interpret evidence labels as paths, contact Windows, mutate input, or suggest automatic fixes. Exit status `0` means all modeled rows match the **synthetic** expectations, `1` means differences or incomplete evidence, and `2` means invalid input. Times and evidence labels are required but not independently authenticated. The enabled synthetic account represents the lesson 43 style of test, not the disabled lesson 42 fixture. This simplified case uses the same approved parent before and after.

**Exercise:** Before opening the output, list which checks differ, which lack evidence, and whether you would accept the simulated handover. Identify one piece of evidence that would change each decision.

**Annotated solution:**

| Case | Expected outcome | Why / next evidence |
| --- | --- | --- |
| `challenge.json` | `DIFFERENCES`: five differences and one not tested | Wrong lab DNS and disabled firewall are separate baseline discrepancies. Recollect active-adapter DNS and effective firewall profile after an approved correction. SID and group mismatches invalidate the identity/access claim even if GUID and location match; reconcile against the original identity and intended group record, without granting membership merely to pass a check. The prohibited file test failed; retain the result and investigate both share and NTFS rights with the intended fresh token. Fresh sign-in is not tested and needs its own observation. Do not accept the handover. |
| `matched.json` | `MATCHES_RECORDED_EXPECTATIONS`: 18 matches | All modeled fields and functional labels agree; this is not Windows, permission, backup, or restore evidence. |
| `missing-evidence.json` | `INCOMPLETE`: 13 not tested | Baseline and object evidence references are blank; matching values cannot substitute for observations. Five functional rows carry synthetic evidence labels, but cannot fill either gap. |

Do not insert real SIDs, service data, passwords, transcripts or backup paths into these fixtures or source control. For actual lab results, use the lesson worksheets and approved restricted storage instead.
