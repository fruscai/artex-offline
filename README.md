# ARTEX offline evidence contract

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

## Contributing

Change one claim in a copy of `fixtures/valid_receipt.txt` and compare it with `fixtures/dummy_record.txt`. Add a rejection case to `test_evidence_contract.py` for every new validation rule. Keep both examples fictional.

From the repository root, run the following check in a POSIX shell.

```sh
python3 -B -m unittest test_evidence_contract
```
