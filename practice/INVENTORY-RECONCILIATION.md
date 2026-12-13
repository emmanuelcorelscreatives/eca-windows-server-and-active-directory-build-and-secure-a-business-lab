# Saved-lesson inventory reconciliation

## Authority and correction

The immutable saved `source.json` and `resources.json` inventories contain **49 lessons and 87 original resource slots**. Saved lesson IDs and slot ordinals remain unchanged. They describe multiple illustrative inventories, not one executable deployment. The prior local commit `bd86964` changed lesson 12 to lesson 6 values and claimed direct continuity; that assumption did not match the saved lesson. This successor restores lesson 12's saved DC1 / CLIENT1 / 10.50.0.10 / 10.50.0.20 / corp.example.com example while retaining its defensive prerequisites and no-live-operation boundaries. Original files and the prior successor remain in Git history; no saved script, scene, production record or media was rewritten.

Lesson 6 uses LAB-PRIVATE, LAB-DC1, LAB-CL1 and 10.50.10.0/24. Lesson 9 uses corp.example.test, lesson 12 corp.example.com, lesson 30 TRAINING/training.example and FS1, lesson 36 DC01/CL01 and lab.example.test, lesson 37 corp.example.test, lesson 40 DC01, and lesson 48 DC1/FS1/WKS1 in lab.example.test on 10.77.20.0/24. These differences cannot safely be fixed by global text replacement or by mutating a lab. They are now explicitly lesson-local illustrations.

## Paper substitution exercise (no Windows required)

1. Select **one** saved lesson row and copy its controller/client/domain/share identifiers into a local worksheet. Mark missing fields UNKNOWN, not inherited from adjacent lessons.
2. Beside it list the intended fictional exercise inventory. Map roles, not strings: e.g. saved lesson 36 controller DC01 → fictional DEF-DC; client CL01 → DEF-CL; domain lab.example.test → defender.example.test. The fixture uses documentation-only 192.0.2.10, not a routable training DC.
3. Mark incompatible assumptions: lesson 40 assumes sole-controller system-state recovery; lesson 39 includes a two-controller case; lesson 42's disabled user is not lesson 43's fresh-sign-in case. No rename/address/domain/authority change is authorized by this map.
4. Check each evidence row's host, account, timestamp and purpose **within that case**. Do not substitute stale evidence from another lesson. An unknown mapping means STOP/UNRESOLVED.

Expected result: a complete role map for the chosen illustration, explicit unknowns, and no change to any real identity, service or network. The new defender cluster uses only its own labeled fictional inventory and never invokes any Windows handout.

## Saved lesson ledger

Tokens below are extracted from saved description/objective/script/scenes/resources as a navigation aid, not verification of a deployed environment. Generic words such as TRAINING are not proof of a domain name. Use the full saved lesson for context. All 87 original slots are exhaustively pinned in the private parent handoff; none is repurposed for the new cluster.

| Lesson | Saved ID | Saved title | Inventory tokens / scope | Original slots |
| --- | --- | --- | --- | --- |
| 1 | `section-01-lesson-01` | Course Introduction and Landing-Page Video | `TRAINING` | 0 |
| 2 | `section-02-lesson-01` | Topology | `10.0.0.0`; `10.255.255.255`; `10.50.0.0`; `10.50.0.1`; `10.50.0.10`; `10.50.0.100`; `10.50.0.11`; `10.50.0.19`; `10.50.0.199`; `10.50.0.2`; `10.50.0.20`; `10.50.0.200`; `10.50.0.254`; `10.50.0.255`; `10.50.0.9`; `10.50.0.99`; `CL01`; `DC01`; `DC02`; `LAB-CL01`; `LAB-CL02`; `LAB-DC01`; `LAB-DC02`; `LAB-DC03`; `LAB-INT`; `TRAINING` | 2 |
| 3 | `section-02-lesson-02` | Server setup | No named inventory token extracted; use the lesson worksheet | 2 |
| 4 | `section-02-lesson-03` | Roles | `CLIENT01`; `DC01`; `FS01`; `TRAINING` | 1 |
| 5 | `section-02-lesson-04` | Recovery preparation | No named inventory token extracted; use the lesson worksheet | 1 |
| 6 | `section-02-lesson-05` | Guided build: Business lab and server baseline | `10.50.10.0`; `10.50.10.10`; `10.50.10.20`; `CL1`; `DC1`; `LAB-CL1`; `LAB-DC1`; `LAB-PRIVATE`; `TRAINING` | 2 |
| 7 | `section-02-lesson-06` | Challenge and review: Business lab and server baseline | `LAB-CL1`; `LAB-SRV1`; `TRAINING` | 3 |
| 8 | `section-03-lesson-01` | Forest and domain | `CORP`; `CORP.EXAMPLE.COM`; `TRAINING` | 1 |
| 9 | `section-03-lesson-02` | Domain controller setup | `CORP`; `CORP.EXAMPLE.TEST`; `LAB-DC1`; `TRAINING` | 2 |
| 10 | `section-03-lesson-03` | DNS | `10.20.30.10`; `10.20.30.99`; `CORP.EXAMPLE.TEST`; `DC1`; `TRAINING` | 1 |
| 11 | `section-03-lesson-04` | Client join | `CLIENT01`; `LAB.EXAMPLE`; `TRAINING` | 1 |
| 12 | `section-03-lesson-05` | Guided build: Active Directory and DNS | `10.50.0.10`; `10.50.0.20`; `CLIENT1`; `CORP`; `CORP.EXAMPLE.COM`; `DC1`; `TRAINING` | 2 |
| 13 | `section-03-lesson-06` | Challenge and review: Active Directory and DNS | `10.30.0.10`; `10.30.0.20`; `10.30.0.99`; `CORP.EXAMPLE.TEST`; `DC1`; `WS1` | 3 |
| 14 | `section-04-lesson-01` | Identity lifecycle | `TRAINING`; `TRAINING.EXAMPLE` | 2 |
| 15 | `section-04-lesson-02` | Group design | `TRAINING` | 1 |
| 16 | `section-04-lesson-03` | Organizational units | `AD.EXAMPLE.COM`; `TRAINING` | 1 |
| 17 | `section-04-lesson-04` | Delegation | `CORP`; `CORP.CONTOSO.COM` | 3 |
| 18 | `section-04-lesson-05` | Guided build: Users, groups and delegation | `CORP`; `CORP.EXAMPLE.COM`; `TRAINING` | 1 |
| 19 | `section-04-lesson-06` | Challenge and review: Users, groups and delegation | `LAB.EXAMPLE` | 2 |
| 20 | `section-05-lesson-01` | Policy processing | `AD.EXAMPLE`; `TRAINING` | 1 |
| 21 | `section-05-lesson-02` | Baseline settings | No named inventory token extracted; use the lesson worksheet | 2 |
| 22 | `section-05-lesson-03` | Resultant policy | `TRAINING` | 2 |
| 23 | `section-05-lesson-04` | Troubleshooting | `CL1`; `CORP`; `CORP.EXAMPLE.COM`; `DC1` | 2 |
| 24 | `section-05-lesson-05` | Guided build: Group Policy and endpoint baseline | `TRAINING` | 2 |
| 25 | `section-05-lesson-06` | Challenge and review: Group Policy and endpoint baseline | No named inventory token extracted; use the lesson worksheet | 2 |
| 26 | `section-06-lesson-01` | Shares and NTFS | `FS1` | 1 |
| 27 | `section-06-lesson-02` | Group-based access | `CORP`; `FS01` | 1 |
| 28 | `section-06-lesson-03` | Auditing | `FS1`; `TRAINING` | 2 |
| 29 | `section-06-lesson-04` | Recovery options | `TRAINING` | 1 |
| 30 | `section-06-lesson-05` | Guided build: File services and access | `FS1`; `TRAINING`; `TRAINING.EXAMPLE` | 4 |
| 31 | `section-06-lesson-06` | Challenge and review: File services and access | `CLIENT1`; `FS1`; `TRAINING` | 2 |
| 32 | `section-07-lesson-01` | Update process | No named inventory token extracted; use the lesson worksheet | 3 |
| 33 | `section-07-lesson-02` | Privileged access | `CL1` | 2 |
| 34 | `section-07-lesson-03` | Event logs | `TRAINING` | 1 |
| 35 | `section-07-lesson-04` | Baseline review | `CORP`; `CORP.EXAMPLE`; `FS01` | 3 |
| 36 | `section-07-lesson-05` | Guided build: Patching, security and monitoring | `10.40.6.10`; `CL01`; `DC01`; `LAB.EXAMPLE.TEST` | 2 |
| 37 | `section-07-lesson-06` | Challenge and review: Patching, security and monitoring | `CLIENT01`; `CORP.EXAMPLE.TEST`; `DC01` | 2 |
| 38 | `section-08-lesson-01` | Backup scope | `TRAINING` | 1 |
| 39 | `section-08-lesson-02` | Restore choices | `CORP`; `CORP.CONTOSO.COM`; `DC1`; `DC2`; `TRAINING` | 2 |
| 40 | `section-08-lesson-03` | Isolated recovery | `DC01`; `TRAINING` | 2 |
| 41 | `section-08-lesson-04` | Verification | `CLIENT1`; `CORP`; `CORP.EXAMPLE.COM`; `DC1`; `DC2`; `FILE1` | 1 |
| 42 | `section-08-lesson-05` | Guided build: Backup and directory recovery | `TRAINING` | 2 |
| 43 | `section-08-lesson-06` | Challenge and review: Backup and directory recovery | `FS1` | 1 |
| 44 | `section-09-lesson-01` | Joiner/mover/leaver | `FS1` | 2 |
| 45 | `section-09-lesson-02` | Policy failure case | `AD.EXAMPLE.TEST`; `CL01` | 2 |
| 46 | `section-09-lesson-03` | Security review | `AD.EXAMPLE.TEST`; `DC1`; `FS1` | 1 |
| 47 | `section-09-lesson-04` | Handover | `TRAINING` | 1 |
| 48 | `section-09-lesson-05` | Guided build: Capstone business administration | `10.77.20.10`; `10.77.20.20`; `10.77.20.30`; `DC1`; `FS1`; `LAB.EXAMPLE.TEST`; `TRAINING`; `WKS1` | 4 |
| 49 | `section-09-lesson-06` | Challenge and review: Capstone business administration | `TRAINING` | 2 |
