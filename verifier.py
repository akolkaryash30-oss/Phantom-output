"""Rule-based baseline. Reads only the case files, never the folder label.
It relies on the fixed text format written by simulator.py."""
import json, re
from pathlib import Path

def verify(folder):
    ledger = json.loads((folder / "sales_ledger.json").read_text())
    log = (folder / "shift_log.txt").read_text()
    memo = (folder / "subcontract_memo.txt").read_text()
    sold = sum(i["qty"] for i in ledger["invoices"])
    opening = int(re.search(r"Opening stock BR-20: (\d+)", log).group(1))
    minutes = int(re.search(r"Cycle time: (\d+)", log).group(1))
    hours = sum(int(h) for h in re.findall(r"run hours: (\d+)", log))
    received = sum(int(q) for q in re.findall(r"GRN-\d+ received (\d+)", memo))
    supply = opening + hours * 60 // minutes + received
    gap = max(0, sold + ledger["closing_stock"] - supply)
    return ("UNSUPPORTED" if gap else "SUPPORTED"), gap

if __name__ == "__main__":
    for case in sorted((Path(__file__).parent / "data").iterdir()):
        if case.is_dir():
            print(case.name, *verify(case))
