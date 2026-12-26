# Contributing to ARTEX offline evidence contract

Change one claim in a copy of `fixtures/valid_receipt.txt` and compare it with `fixtures/dummy_record.txt`. Add a rejection case to `test_evidence_contract.py` for every new validation rule. Keep both examples fictional.

From the repository root, run the following check in a POSIX shell.

```sh
python3 -B -m unittest test_evidence_contract
```

## What to include in a change

Add a test that swaps the two valid rows and another that changes only the line number. Check the rejection independently of row order.

Include the revision you tested and the first failing step. See [setup and troubleshooting](README.md) and [security guidance](SECURITY.md).
