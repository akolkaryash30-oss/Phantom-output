# PhantomOutput

**A small, reproducible pilot for evidence-grounded reasoning over conflicting business records.**

PhantomOutput asks whether an evaluator can distinguish a recorded claim from independently corroborating evidence when several documents describe the same business event.

The current prototype uses a fictional CNC manufacturer and a matched pair of synthetic cases. Both report 10,000 parts sold. One contains no goods-receipt evidence for a claimed external supply; the other contains three goods-receipt notes that reconcile the shortfall.

> **Research status:** early pilot prototype, not a validated benchmark and not a fraud detector. The current two-case dataset is suitable for demonstrating the mechanics and testing the deterministic baseline, not for making claims about general model performance.

## Quick start

Requirements: Python 3.8 or later. The current scripts use only the Python standard library.

```bash
git clone https://github.com/akolkaryash30-oss/Phantom-output.git
cd Phantom-output
python3 simulator.py
python3 verifier.py
python3 -m unittest discover -s tests -v
```

The simulator regenerates the two cases under `data/`. The verifier prints:

```text
case_01_tp UNSUPPORTED 3740
case_02_hn SUPPORTED 0
```

These are **deterministic rule-based baseline outputs**, not LLM results.

## Exploratory manual model results

The following results are from the author's repeated manual trials in incognito sessions. Each cell reports the number of correct responses across three attempts for that case.

| Model | Legitimate case | Unsupported case |
|---|---:|---:|
| Gemini | 3/3 correct | 3/3 correct |
| ChatGPT | 3/3 correct | 3/3 correct |

These are small-sample, exploratory observations—not a benchmark score or evidence of general model performance. Incognito sessions reduce the influence of an existing signed-in chat history, but do not by themselves establish a controlled experiment or guarantee that a model had no relevant prior context.

The current report records the aggregate outcomes. For a fully auditable evaluation, the next step is to publish or archive the exact prompt, model/version, trial dates, neutralized input files, unedited responses and scoring rubric for each of the six trials per model. Do not describe these repeated attempts as six independent model samples; the case-level sample remains very small.

## Pilot cases

| Case | External-receipt evidence in case documents | Baseline result | Unreconciled quantity |
|---|---|---|---:|
| `case_01_tp` | Quotation only; no goods-receipt notes | `UNSUPPORTED` | 3,740 |
| `case_02_hn` | Three goods-receipt notes totalling 3,740 | `SUPPORTED` | 0 |

Both cases contain the same sales invoices, opening stock, machine run-hours and cycle-time assumptions. The difference is the corroborating receipt evidence.

The ledger field `other_receipts_booked` is deliberately **not treated as independent proof of receipt** by the verifier. A booked aggregate claim does not substitute for the underlying goods-receipt records.

## Baseline calculation

The current fixed-format verifier computes:

- reported sales = sum of invoice quantities;
- implied internal production capacity = total recorded machine run-hours × 60 ÷ stated cycle time;
- evidenced external receipts = sum of quantities on `GRN-...` lines;
- available supply = opening stock + implied capacity + evidenced external receipts;
- unexplained quantity = max(0, reported sales + closing stock − available supply).

A positive unexplained quantity is labelled `UNSUPPORTED`; zero is labelled `SUPPORTED` under these simplified assumptions.

This is a consistency check, not a conclusion about intent, fraud, actual production, document authenticity or accounting treatment.

## Running a model evaluation without leaking labels

The directory names in `data/` contain case identifiers and should **not** be shown to a model. For a manual blind trial:

1. Copy the files *inside* one case directory to a fresh, neutrally named directory (for example, `case_A/`).
2. Provide only those case documents and the same task prompt to the model.
3. Do not provide this README, `verifier.py`, expected outputs, parent directory names or any answer key.
4. Record the model name/version, date, exact prompt, files supplied, raw response and scoring decision.
5. Randomize case order and repeat trials; do not count repeated prompts to the same model as independent model samples.

The `pilot_as_run/` directory preserves an earlier exploratory manual run with six-file cases. Its case numbering differs from `data/`; do not conflate those manual observations with the deterministic baseline outputs above.

## Repository layout

```text
.
├── data/                 # two synthetic, labelled pilot cases
├── pilot_as_run/         # preserved exploratory manual-run materials
├── tests/                # standard-library regression tests
├── docs/
│   └── methodology.md    # assumptions, leakage controls and limitations
├── .github/workflows/
│   └── tests.yml         # CI on pushes and pull requests
├── simulator.py
└── verifier.py
```

## Limitations and next experiments

- Only two synthetic cases exist; no generalization claim is justified.
- The parser relies on the exact text formats emitted by `simulator.py`.
- Machine capacity is inferred from run-hours and a nominal cycle time; downtime, yield loss, scrap, work-in-progress and machine-level constraints are simplified.
- The baseline does not validate supplier identity, purchase-order authenticity, invoice payment or the authenticity of goods-receipt notes.
- The current labelled directory structure is not a blind benchmark distribution.
- The preserved manual model observations are exploratory and are not a controlled, independently replicated model comparison.

Next steps should expand the case set, separate hidden labels from model-facing inputs, pre-register scoring rules, add incomplete/conflicting-document conditions, and compare multiple model families against deterministic and human baselines.

## Data provenance

All company names, records, quantities and events in the pilot are fictional and synthetic. The initial synthetic data was created with AI assistance and should be reviewed before being used as a formal benchmark.

## License

No license has been added yet. Until a license is selected, the repository is publicly viewable but reuse permissions are not explicitly granted.
