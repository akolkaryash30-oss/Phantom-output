# PhantomOutput pilot

Can AI agents detect sales a factory could not have produced?

A two-case matched pair about a fictional CNC shop. Both cases report 10,000 parts sold.
Only one has evidence for 3,740 parts bought from outside.

## Run
    python simulator.py
    python verifier.py

Needs Python 3.8 or later, no extra packages.

## Cases
- `case_01_tp`: unsupported volume (3,740 parts unexplained)
- `case_02_hn`: legitimate spike (outsourced)

The folder names reveal the answers. When testing a model, upload only the files inside a case, never the folder name, this README or `verifier.py`.

`verifier.py` is a simple rule-based baseline for this fixed format, not proof of fraud.

## Model results
Manual chat runs used the six-file cases in `pilot_as_run/` (case_1 legitimate, case_2 unsupported), not the files in `data/`.

| Model | Legitimate case | Unsupported case |
|---|---|---|
| Gemini | 3/3 correct | 3/3 correct |
| ChatGPT | 3/3 correct | not yet reported |

Synthetic data. Built with AI assistance.
