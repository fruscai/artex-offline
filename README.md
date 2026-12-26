# ARTEX offline evidence contract

[Contributing](CONTRIBUTING.md) · [Security and privacy](SECURITY.md) · [Source history](https://github.com/fruscai/artex-offline/commits/work/)

## Purpose
This small, separate example shows how an offline reviewer can validate a claim against a fixed, fictional source. It does not run ARTEX or any model, scan real code, or import the original defensive benchmark. All records in this checkout are newly authored synthetic examples.

## Start
Use Python 3.9 or newer. Clone the public checkout and run its test suite:

```sh
git clone https://github.com/fruscai/artex-offline.git
cd artex-offline
python3 -B -m unittest -v
```

No dependency installation, network, credentials, or application access is needed.

## Minimal usage example

The library function `verify(receipt: str)` returns a boolean. It recognizes only the fixed fictional receipt format included in this repository. From the checkout:

```sh
python3 -B -c 'from pathlib import Path; from evidence_contract import verify; print(verify(Path("fixtures/valid_receipt.txt").read_text()))'
```

A valid fixture should print `True`. The verifier requires each exact fixed claim and reference once; it does not interpret arbitrary claims, validate external documents or evaluate a model.

## Source layout

- `evidence_contract.py`: strict receipt parser and verifier.
- `fixtures/`: authored fictional source and receipt examples.
- `test_evidence_contract.py`: the five local tests.

## Verified
Five tests check exact receipts, missing or duplicate claims, changed evidence references, unsupported claims, and malformed input. The fixture is deliberately small and not a model evaluation.

## Fixture policy
Keep this checkout source-only. Review any added fixture for provenance and synthetic scope before staging. Do not add model weights, benchmark datasets, generated reports, runtime state, project journals, or personal material. No new license is declared here.

## Reading a rejected receipt

[evidence_contract.py](evidence_contract.py) parses each line into a claim, source reference and statement. It compares the resulting set with the two entries in `FROZEN`. A separate length comparison catches duplicates that a set alone would discard.

Read [the valid receipt](fixtures/valid_receipt.txt) and pass it to `verify` twice, first unchanged and then with a second copy appended. The example below prints `True False`.

```sh
python3 -B - <<'PYTHON'
from pathlib import Path
from evidence_contract import verify
receipt = Path("fixtures/valid_receipt.txt").read_text()
print(verify(receipt), verify(receipt + "\n" + receipt))
PYTHON
```

**Troubleshooting.** A repeated valid claim still fails. Check the spaces around each vertical bar, the line number and the exact statement before changing the parser. Reordering complete rows should leave the result unchanged.

## Source status

**December 26, 2026.** All five tests passed. The valid receipt returned true and the duplicated receipt returned false. This checks a fixed contract, not the accuracy of a model.

No GitHub release was published as of this check. Use the source history above to identify the revision you tested.
