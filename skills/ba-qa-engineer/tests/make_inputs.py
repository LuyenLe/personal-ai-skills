#!/usr/bin/env python3
"""Writes the synthetic CSV inputs used by tests (no real data). Run: python3 tests/make_inputs.py"""
import csv, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inputs")
os.makedirs(D, exist_ok=True)

def w(name, header, rows):
    with open(os.path.join(D, name), "w", newline="") as f:
        c = csv.writer(f); c.writerow(header); c.writerows(rows)

REQ = [  # id,title,priority,impact,likelihood,depends_on,parent,version
 ("R01","Card payment authorisation","critical",5,3,"","","1"),
 ("R02","Refund processing","high",5,3,"","","1"),
 ("R03","Receipt email","medium",2,2,"","","1"),
 ("R04","Currency rounding","high",4,3,"R01","","1"),
 ("R05","Saved cards","high",4,2,"R01","","1"),
 ("R06","Retry payment on timeout","critical",5,3,"R01","","1"),
 ("R07","Audit log","medium",3,2,"","","1"),
 ("R08","Admin report","low",1,2,"","","1"),
 ("R09","Coupons","medium",2,3,"R01","","1"),
 ("R10","3-D Secure challenge","critical",5,2,"R01","","1"),
 ("R11","Partial refund","high",4,3,"","R02","1"),
 ("R12","Merchant dashboard","low",1,1,"","","1"),
]
w("reqs.csv",["req_id","title","priority","impact","likelihood","depends_on","parent","version"],REQ)
TESTS = [("TC-001","R01"),("TC-002","R01"),("TC-003","R01;R04"),("TC-004","R02"),("TC-005","R02;R11"),("TC-006","R03"),
 ("TC-007","R04"),("TC-008","R05"),("TC-009","R05"),("TC-010","R06"),("TC-011","R06"),("TC-012","R07"),("TC-013","R08"),
 ("TC-014","R09"),("TC-015","R09"),("TC-016","R10"),("TC-017","R11"),("TC-018","R01"),("TC-019","R99"),("TC-020","")]
w("tests.csv",["test_id","req_ids","title"],[(t,r,f"synthetic test {t}") for t,r in TESTS])
ST = {t:"PASS" for t,_ in TESTS}
ST.update({"TC-010":"BLOCKED","TC-011":"BLOCKED","TC-016":"NOT_RUN"})
w("results.csv",["test_id","status"],list(ST.items()))
DEF = [("D-001","Critical","Open","test","N","R06","Double charge when retry follows a gateway timeout"),
 ("D-002","High","Fixed","test","N","R02","Refund total off by one cent"),
 ("D-003","High","Deferred","test","N","R05","Saved card label truncated"),
 ("D-004","Medium","Closed","test","N","R03","Receipt shows wrong locale"),
 ("D-005","Low","Closed","test","Y","R08","Report column misaligned"),
 ("D-006","Medium","Closed","production","N","R09","Coupon applied twice"),
 ("D-007","Medium","Rejected","test","N","R04","Duplicate of D-002"),
 ("D-008","Medium","Reopened","test","Y","R04","Rounding wrong for JPY"),
 ("D-009","High","Closed","production","N","R01","Authorisation fails for long names")]
w("defects.csv",["defect_id","severity","status","found_in","reopened","req_id","title"],DEF)

# ---- dirty-data scenario (B19): vocabulary drift, duplicate id, tests with no result row, mixed severity labels
w("dirty_reqs.csv",["req_id","title","priority"],[("R1","Login","P1"),("R2","Invoices","P1"),("R3","Export","P3")])
w("dirty_tests.csv",["test_id","req_ids"],[("T1","R1"),("T2","R1"),("T3","R2"),("T4","R2"),("T5","R2"),("T6","R3"),("T7","R3"),("T8","R3")])
w("dirty_results.csv",["test_id","status"],[("T1","Passed"),("T2","Passed"),("T2","Failed"),("T3","Passed"),("T4","Banana"),("T5","Untested")])
w("dirty_defects.csv",["defect_id","severity","status","found_in","req_id"],[
 ("D1","1 - Critical","Open","test","R1"),("D2","P1","Open","PRD","R2"),("D3","Showstopper","Closed","test","R1"),("D4","Medium","In Progress","test","R3")])
import json as _j
open(os.path.join(D,"criteria.json"),"w").write(_j.dumps({"max_open_critical":0,"min_executed_pct":100,"min_pass_rate_of_executed_pct":95,"max_leakage_pct":10,"all_high_priority_reqs_verified":True},indent=1))
