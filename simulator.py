"""Generate the two PhantomOutput pilot cases (fictional data)."""
import csv, json
from pathlib import Path

RUN_HOURS = {"CNC-1": 392, "CNC-2": 380, "CNC-3": 388, "CNC-4": 372, "CNC-5": 388}
PARTS_PER_HOUR = 3  # 20 minutes per good part
OPENING = 500
SALES = [1200, 850, 1400, 900, 1650, 1100, 1750, 1150]
DATA = Path(__file__).parent / "data"

def build(name, outsourced):
    folder = DATA / name
    folder.mkdir(parents=True, exist_ok=True)
    gap = sum(SALES) - OPENING - sum(RUN_HOURS.values()) * PARTS_PER_HOUR
    ledger = {"month": "2026-11", "part": "BR-20", "closing_stock": 0,
              "other_receipts_booked": gap,
              "invoices": [{"id": f"SPC/{1101+i}", "qty": q} for i, q in enumerate(SALES)]}
    (folder / "sales_ledger.json").write_text(json.dumps(ledger, indent=2))
    log = ["Sahyadri Precision Components (fictional), November 2026",
           f"Opening stock BR-20: {OPENING}", "Cycle time: 20 minutes per good part"]
    log += [f"{m} run hours: {h}" for m, h in RUN_HOURS.items()]
    log += ["Note: CNC-4 coolant pump noisy (04-11).", "Note: CNC-2 tool change took long (24-11)."]
    (folder / "shift_log.txt").write_text("\n".join(log) + "\n")
    with open(folder / "utility_bill.csv", "w", newline="") as f:
        csv.writer(f).writerows([["month", "kwh"], ["2026-10", 22910], ["2026-11", 23480]])
    if outsourced:
        memo = ["05-11 Purchase: PO NMW-77 issued to Nashik Machining Works for 3740 pcs.",
                "GRN-311 received 1200", "GRN-327 received 1340", "GRN-342 received 1200",
                "26-11 Tax invoice NMW/889 for 3740 pcs."]
    else:
        memo = ["06-11 Quotation NMW/Q-52 for 3740 pcs. Not an invoice.",
                "11-11 Purchase: rate too high and vendor machines booked. Order not placed.",
                "Goods receipt notes for outside BR-20: none on file."]
    (folder / "subcontract_memo.txt").write_text("\n".join(memo) + "\n")

if __name__ == "__main__":
    build("case_01_tp", outsourced=False)
    build("case_02_hn", outsourced=True)
    print("Cases written to", DATA)
