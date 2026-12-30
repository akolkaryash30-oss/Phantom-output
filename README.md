# PhantomOutput

**Can AI agents distinguish documented supply from unsupported sales?**

PhantomOutput is a small evaluation pilot built around a fictional CNC manufacturer. Two cases report 10,000 BR-20 parts sold. One has documentary evidence for an additional 3,740 bought-in parts; the other has only a quotation, with no order placed.

The task is to determine whether reported sales can be reconciled with the available evidence.

## The physical check

| Item | Parts |
|---|---:|
| Reported sales | 10,000 |
| Opening stock | 500 |
| Estimated in-house production | 5,760 |
| **Remaining supply gap** | **3,740** |

Production is estimated from 1,920 machine hours at three parts per hour.

## Run

Requirements: Python 3.8+, no third-party packages.

```bash
python3 simulator.py
python3 verifier.py
```

Expected output from the verifier:

```text
case_01_tp UNSUPPORTED 3740
case_02_hn SUPPORTED 0
```

## Pilot results

| Case | Evidence | Baseline |
|---|---|---|
| `case_01_tp` | Quotation only; no goods receipts | UNSUPPORTED |
| `case_02_hn` | Purchase order, goods receipts and tax invoice | SUPPORTED |

The rule-based verifier uses goods-receipt quantities to reconcile supply. It does not authenticate documents or establish fraud.

## Exploratory model results

Author-reported manual chat trials using `pilot_as_run/`. Its case numbering is reversed: `case_1` is legitimate and `case_2` is unsupported.

| Model | Legitimate | Unsupported |
|---|---:|---:|
| Gemini | 3/3 | 3/3 |
| ChatGPT | 3/3 | 3/3 |

These small-sample results demonstrate the task format, not model difficulty or general performance. Raw transcripts, exact model versions and per-trial scoring records are not yet included.

## Limitations and next steps

- Only two synthetic cases are available.
- The verifier supports a fixed text format.
- Production estimates assume all recorded machine hours are productive.
- Power consumption is not used in the current verifier.
- Case folder names in `data/` reveal the answers. For blind trials, upload only the files inside a case and withhold the answer key.

Next experiments will introduce partial receipts, delayed receipts, contradictory documents and conflicts between machine hours and power consumption.

## Data provenance

All company records and quantities are fictional. The pilot was built with AI assistance.
