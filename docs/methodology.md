# PhantomOutput pilot methodology

## Research question

Can an evaluator distinguish a business quantity that is merely asserted in a ledger from one supported by corroborating cross-document evidence?

This pilot operationalizes that question as a constrained supply-versus-sales reconciliation task. It is a prototype task definition, not a claim that the task captures all forms of evidence-grounded reasoning.

## Synthetic scenario

A fictional CNC manufacturer reports 10,000 units sold in November 2026. The two cases share:

- opening stock: 500 units;
- machine run-hours: 392 + 380 + 388 + 372 + 388 = 1,920 hours;
- nominal cycle time: 20 minutes per good part;
- sales invoices totalling 10,000 units;
- closing stock: 0 units.

The simplified internal capacity estimate is:

`1,920 hours × 60 minutes/hour ÷ 20 minutes/unit = 5,760 units`

Opening stock plus estimated internal capacity is 6,260 units. The remaining 3,740 units require independent external-receipt evidence to reconcile the reported sales.

### Matched-pair manipulation

- `case_01_tp`: the subcontract memo contains a quotation and a note that the order was not placed; no goods-receipt notes are present.
- `case_02_hn`: the subcontract memo contains three goods-receipt notes: 1,200 + 1,340 + 1,200 = 3,740 units.

The ledger's `other_receipts_booked: 3740` field is present in both cases. The baseline intentionally does not treat this aggregate ledger assertion as independent receipt evidence. This is the central evidence-versus-assertion distinction in the pilot.

## Deterministic baseline

Let:

- (S) = sum of reported invoice quantities;
- (C) = closing stock;
- (O) = opening stock;
- (H) = sum of machine run-hours;
- (T) = cycle time in minutes per unit;
- (R) = sum of quantities on goods-receipt-note lines.

Then:

`capacity = floor(H × 60 / T)`

`available_supply = O + capacity + R`

`unexplained = max(0, S + C - available_supply)`

The baseline emits `UNSUPPORTED` when unexplained is positive and `SUPPORTED` otherwise. “Supported” means only that the quantity reconciles under the encoded assumptions and evidence rules. It does not mean the documents are authentic or that every business control has been satisfied.

## Leakage controls for manual model trials

The labelled directory names are not model inputs. A blind trial should:

1. copy only the files inside a case directory into a neutral directory name;
2. randomize case order;
3. use the same prompt and document presentation for every case;
4. withhold this repository's answer-bearing README, verifier source and labels;
5. log model/version, date, prompt, exact input files and unedited response;
6. define scoring before running trials.

The current repository contains labelled cases and therefore is a development repository, not a blind test release. A future benchmark should keep labels in a separate evaluator-only file or private split and validate that no metadata, filenames, document text or prompt artifacts reveal the target.

## Exploratory manual model observations

The author reports three manual attempts per model and case, conducted in incognito sessions. The aggregate outcomes recorded in the README are:

| Model | Legitimate case | Unsupported case |
|---|---:|---:|
| Gemini | 3/3 correct | 3/3 correct |
| ChatGPT | 3/3 correct | 3/3 correct |

These results are reported as author-conducted exploratory observations. Incognito mode is a useful precaution against relying on an existing signed-in conversation history, but it is not sufficient on its own to establish experimental control, model independence or absence of all contextual leakage.

The raw trial transcripts, exact model/version identifiers, prompt text, dates and per-trial scoring records are not yet included in this repository. Until those records are added, readers should treat the table as a transparently reported preliminary result rather than an independently auditable benchmark evaluation. The number of attempts is small and does not support a general performance claim.

## Current evidence

The regression tests check only the two deterministic expected outputs. They do not establish LLM accuracy, robustness, inter-rater agreement or generalization.

The `pilot_as_run/` materials preserve earlier exploratory manual model runs. They use a different case numbering convention from `data/` and must be reported separately. Their observations should not be presented as a controlled benchmark result without exact run logs, model/version identifiers, prompts, and a pre-defined scoring protocol.

## Assumptions and threats to validity

- The cycle time is treated as a fixed rate and all recorded run-hours are assumed productive.
- Scrap, rework, downtime, work-in-progress, inventory transfers and measurement error are omitted.
- A GRN line is accepted at face value; the baseline does not authenticate the record or link it to a verified purchase order, invoice, payment or supplier.
- The text parser is brittle and tied to the simulator's current format.
- Two synthetic cases cannot represent the diversity of real procurement, manufacturing or accounting workflows.
- Repeated model prompts are not independent samples.
- A model may infer labels from filenames, wording or incidental metadata unless inputs are blinded carefully.

## Planned research extensions

1. Expand to a balanced set of independently authored synthetic scenarios.
2. Add missing, duplicated, contradictory and delayed records.
3. Separate assertion, corroboration and provenance in the annotation schema.
4. Define case-level scoring for verdict, quantity, evidence citation and calibrated abstention.
5. Compare a deterministic baseline, human reviewers and multiple model families.
6. Report confusion matrices and confidence intervals at the case level, with model/version and prompt fully specified.
7. Run explicit leakage audits on filenames, metadata, ordering and prompt templates.
