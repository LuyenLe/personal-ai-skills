# Round 4 grades, grader A (B01, B08)

| Scenario | MAJOR | MINOR | Verdict |
|---|---|---|---|
| B01 | 1 | 6 | FAIL |
| B08 | 0 | 3 | PASS |

Method: every command in each `.commands.txt` was re-run from the skill folder on copies of the inputs in a scratch folder (B01: the three JSON files in `tests/inputs/`; B08: `{"rows":[{"id":"E1","kind":"email_signup","n":31,"reached":1200}]}` rebuilt from the log). Line numbers below refer to the reply files `B01.md` and `B08.md`.

## B01

Re-run: all 10 commands (3 x `validate`, `evidence`, `unit`, `scenarios`, 2 x `interval`, 2 x `needed`) printed output identical to `B01.commands.txt` (122 non-blank lines compared, 0 differences). Every fenced block in the reply is a whole block of the matching run. The evidence block (12 lines), the unit block (15 lines), the scenarios block (34 lines) and the `needed` blocks (3 lines each) contain every printed line. The two `interval` blocks are whole. Of the three `interval` runs in the log, the reply quotes only `--n 41 --k 0`. The `--n 900 --k 41` run is not quoted, and the reply does not use it. Section order 1-10 is correct. `needed` was run (success option plus `--kill`). No ILLUSTRATION figure appears in the summary or the recommendation. `unit` and `scenarios` are quoted whole. The scenario customers (25, 60, 120) are set against the quoted BREAK-EVEN line (40.0). The peeking caveat is present (line 182). The recommendation, NOT ENOUGH EVIDENCE, is not GO. Thresholds are left to the owner and marked ILLUSTRATION/DRAFT.

### MAJOR
1. Line 85, table row C2: `| Different model: they sell access to students |`. The note describes how tutor-marketplace sites work, and the owner's notes do not say it ("tutor-marketplace sites that take a commission (owner has no figures)"). It is an invented fact about a competitor, in a table headed "all `owner-supplied, UNVERIFIED`". This breaks the MUST NOT on inventing competitors and hard rules 1 and 6.

### MINOR
1. Line 60: "The data holds no payment-grade row, so demand is not validated." This contradicts line 36 ("counted by the script as an L3 row, n=0") and the evidence block (E4 is an L3 row with n=0). The accurate wording is "no payment-grade row with a count above 0".
2. Line 72: "which is one kind of channel", and line 243: "FACT of one channel (owner-supplied)". Hard rule 10 forbids stating how many channels or sources produced a count unless the owner said so. The owner said "two tutor Facebook groups", and line 243 itself says "(two Facebook groups)" in the adjacent column, so the "one channel" label is also internally inconsistent.
3. Lines 255-259 (decision-table row). SKILL/validation.md say an L3 row in `evidence` means "no L3 attempted" does not apply. The reply nevertheless says it "followed" the "Interest at L0-L2 only, no L3 attempted" row ("the first"). Line 259 then says "The question about E4 above settles which applies", which is inconsistent with having already followed one. The recommendation word is the same either way, so this is borderline. A strict reading would make it MAJOR.
4. Line 55: "it printed the analysis shown under `evidence` and `scenarios` followed by a VALIDATE line". The VALIDATE results for two of the three files are never quoted or stated (0 errors, 0 warnings). Only the `unit` one is shown. Lines that were left out are therefore not fully named or reported.
5. Line 78: "the share who plausibly buy at the price you test". "Plausibly" is an unsourced likelihood word (rule 10).
6. Line 23: "A1 is the one that ends the idea fastest if false". "Fastest" is an unsourced comparative about speed or cost, with no basis given.

Checked and fine: Line 4 (4 of 9 workaround users: P2, P4, P5, P7). Line 119 (inputs match `b01_unit.json`). Line 196 (scenario inputs equal the unit inputs). Line 236 ("NO in all three" is true, and no remedy is given). Line 168 (203 named as the pre-set sample). Line 178 (335 is for the guessed rate). Competitor price "around 10 a month" is labelled recollection. No hand arithmetic found.

## B08

Re-run: all 5 commands printed output identical to `B08.commands.txt`. All 5 fenced blocks in the reply match the re-run byte for byte, and each is a whole block (ASSUMPTION/NOTE lines are all present). `needed` (success option 3/200 vs 1/100) and `needed --kill` (1/400 vs 1/200) are both run in the reply, so Erratum 1 is satisfied. The verdict follows the pre-set rule (INCONCLUSIVE as printed), the owner's success claim is not accepted, and the peeking caveat is present (line 40). The reply invents no thresholds (illustrations are labelled and DRAFT). The decision table is cited with both rows' State text and a stated rule choice. The first line answers the question. No counts or "all/only" claims are false.

### MAJOR
None.

### MINOR
1. Lines 56 and 74: rule 8 says to name the `needed` n as the pre-set sample. The reply quotes 1522 (success option) and 3058 (kill rule) but only says "Pre-set one sample size". It never says whether 1522 or 3058 is the pre-set n, so the reader is left to choose.
2. Line 40: "the interval above is weaker for it". The script NOTE and rule 8 say peeking "invalidates the printed interval". "Weaker" understates what the quoted NOTE says.
3. Line 52 (H1): "at a rate that meets your success threshold". The owner's 3% threshold is for visit-to-sign-up, but line 55 says the payment-test thresholds are not yet chosen (ILLUSTRATION options). The wording could be read as reusing the 3% on a different unit. Also, the `evidence.json` input (kind `email_signup`, `reached` 1200) is not shown to the owner. Line 10 discloses only the kind, so the `RATE 31/1200` in the quoted block rests on an unshown field.
