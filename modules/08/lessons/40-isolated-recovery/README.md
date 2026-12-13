# 40. Isolated recovery

[Course index](../../../../README.md)

## Learning objective

Execute a documented recovery test in the isolated lab and record its steps.

## Inventory scope

This saved lesson may use a different illustrative inventory from adjacent lessons. Check its row in the [saved-lesson reconciliation](../../../../practice/INVENTORY-RECONCILIATION.md) before interpreting names or addresses. No example is an instruction to change a live system.

## Materials

- [Isolated recovery test record](resources/01-Isolated-recovery-test-record.txt) — Keep a reproducible, credential-free record of the backup selected, actions performed, observed responses, and stop conditions.
- [DC01 system-state recovery command sequence](resources/02-DC01-system-state-recovery-command-sequence.txt) — Provide the demonstrated command order while requiring the operator to substitute the actual backup version and stop on mismatches.

## Check your understanding

Use the [recovery stop gates](../../../../practice/offline-ad/README.md#recovery-decision-gates) before any boot or restore action. If any gate is unmet, document a stop; do not claim a restore. A listed backup, completed restore job and successful normal boot are three separate observations. Lesson 41 covers functional verification.

## Next lesson

Next, verify that the restored domain actually serves its users and files.
