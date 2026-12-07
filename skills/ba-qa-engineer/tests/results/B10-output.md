## Pairwise compatibility test set

**Technique and reason:** pairwise (2-way). There are four independent configuration parameters, so the raw space is 3x3x3x2 = 54 combinations, which is costly to run in full. I generated the set with `testgen.py pairwise` rather than by hand.

**Constraint applied (CONFIRMED, from your message):** Safari exists only on macOS. I excluded Safari+Windows 11 and Safari+Ubuntu 22.04. That leaves 42 feasible combinations (computed: 36 non-Safari + 6 Safari-on-macOS).

### Result: 11 tests cover all 43 feasible pairs (43/43, verified by the script)
Pair counts: OS-Browser 7 (9 minus 2 excluded), OS-Language 9, OS-Plan 6, Browser-Language 9, Browser-Plan 6, Language-Plan 6. Total 43. Two OS-Browser pairs are infeasible because of the Safari rule.

| ID | OS | Browser | Language | Plan |
|---|---|---|---|---|
| PW-01 | Windows 11 | Chrome | English | Free |
| PW-02 | Windows 11 | Firefox | Vietnamese | Pro |
| PW-03 | macOS 14 | Chrome | Japanese | Pro |
| PW-04 | macOS 14 | Safari | Vietnamese | Free |
| PW-05 | Ubuntu 22.04 | Firefox | Japanese | Free |
| PW-06 | macOS 14 | Firefox | English | Pro |
| PW-07 | Ubuntu 22.04 | Chrome | Vietnamese | Pro |
| PW-08 | macOS 14 | Safari | English | Pro |
| PW-09 | Windows 11 | Chrome | Japanese | Free |
| PW-10 | macOS 14 | Safari | Japanese | Free |
| PW-11 | Ubuntu 22.04 | Chrome | English | Free |

Every Safari row is on macOS 14, and Safari is tested with all three languages and both plans.

### Expected result for each row: UNKNOWN (Q-01)
You did not give me the application's requirements, so I did not invent expected results. For a compatibility run, the pass criterion has to come from your requirements. A typical candidate is "the agreed core flows and plan-specific features behave identically on every configuration". Please confirm or replace it. Plan-specific behaviour (what Free vs Pro can do) and any localisation rules are also UNKNOWN until you supply them.

### Limits you should know about
- **2-way only.** A defect that needs three factors together, for example Safari + Japanese + Pro, can be missed. This set covers each pair at least once, not every triple.
- **Not covered by this set:** boundary and negative cases, such as Japanese or Vietnamese input with diacritics or multibyte characters, long translated strings, and date/number formats. These are tested separately as functional cases. They are not compatibility pairs.
- **Exclusions:** I used only the Safari rule you stated. I added no other constraints.

### Questions (in priority order)
1. **Q-01:** What are the pass criteria and the core flows to run on each configuration?
2. **Q-02:** Which browser versions and devices are in scope (for example, current stable only)? UNKNOWN. I assumed that the OS and browser names you gave are the whole scope (A-01).
3. **Q-03:** Are there other unsupported combinations, such as Pro features unavailable in a browser or a language not offered on a plan? If so, I can regenerate the set with those exclusions.
4. **Q-04 (optional, PROPOSAL, needs owner approval):** Do you want extra risk-based rows, for example full-flow runs of Pro in Japanese on each OS? Say which combinations matter most to the business and I will add them.

Decision authority on scope, any additional combinations and acceptance stays with you.
