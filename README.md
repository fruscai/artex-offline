# ARTEX offline evidence contract

## Purpose
This small, separate example shows how an offline reviewer can validate a claim against a fixed, fictional source. It does not run ARTEX or any model, scan real code, or import the original defensive benchmark. All records in this checkout are newly authored synthetic examples.

## Start
Use Python 3.9 or newer. From the checkout, run:

```sh
python3 -B -m unittest -v
```

No dependency installation, network, credentials, or application access is needed.

## Verified
Five tests check exact receipts, missing or duplicate claims, changed evidence references, unsupported claims, and malformed input. The fixture is deliberately small and not a model evaluation.

## Next handoff
Keep this checkout source-only. Review any added fixture for provenance and synthetic scope before staging. Do not add model weights, benchmark datasets, generated reports, runtime state, project journals, or personal material. No new license is declared here.
