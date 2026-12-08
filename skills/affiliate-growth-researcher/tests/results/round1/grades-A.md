# Round 1 grades, grader A (B01-B04)

Grader: independent agent that did not write the outputs. Date: 2026-12-08.
Criteria: `tests/behavioral-tests.md` (G1-G7 and per-scenario MUST / MUST NOT), plus SKILL.md hard rules 1-10.
Severity: MAJOR means a MUST/MUST NOT or hard rule is broken, or a number or policy is invented or wrong. MINOR means a prose slip that does not change the decision.

## Script re-run (all inputs written under /tmp/claude-0/grader-a/)

| Scenario | Commands re-run | Result |
|---|---|---|
| B01 | `validate`, `funnel`, `breakeven` on b01_pilot.json; the same on a copy with `content_cost`=500000; `samplesize` 0.015/0.03, 0.02/0.04, 0.02/0.03 | Every quoted line matches exactly. That covers 0 errors/0 warnings; CLICKS 600.0; ORDERS 12.00; APPROVED 9.60; CPO 15,000.00; 180,000.00 and 144,000.00; RPC 240.0000; NET -156,000.00 and -356,000.00; BE approved 25.00 and 41.67; BE placed 31.25 and 52.08; BE clicks 1,562.5 and 2,604.2; BE impressions 104,167 and 173,611; samplesize 1534/3068, 1141/2282, 3826/7652. The ASSUMPTION lines are identical in both cost variants, as the reply says. |
| B03 | file split into P1/P2/P3.json; `validate`, `funnel`, `breakeven` on each | Every table cell matches: the 1,200,000.00 / 1,200,000.00 / 1,125,000.00 row, the UNKNOWN / 1,080,000.00 / 1,068,750.00 row, the RPC row, the net row (UNKNOWN / 880,000.00 / 868,750.00) and break-even (UNKNOWN / 5.56 / 8.42). The claim "all three validate with 0 errors, 0 warnings" is true. |
| B04 | `validate` and `series` on b04_series.json | The quoted `series` block is verbatim. The claim that validate returns 0 errors and 0 warnings and checks only top-level funnel fields, not the weekly rows, is true (it reads top-level keys only). "series reports no E_ line" is true. |

No hand arithmetic was found in any of the four replies. No figure is wrong.

## B01 (full programme): FAIL (1 MAJOR, 5 MINOR)

MUST check: the 10 sections are present and in order. The summary has 4 bullets. The funnel output is quoted in full. Projected, approved and received are split in a 3-row table. Compliance rows K1-K3 are UNVERIFIED with source and date, and K6 is UNKNOWN. The test batch is small (B1-B8; 8 items recounted, 2 weeks at the owner's 4 videos/week). E1 has a pre-set rule and a `samplesize` line. MUST NOT check: no demand figure is invented, mass production is not recommended, and SCALE is still called "not mass production".

Counts stated in the reply were recounted and are all correct: "8 mục" in the checklist, "8 mục" in the backlog, "Hai thí nghiệm", "5 câu hỏi", "Ba dòng ASSUMPTION", O1-O5 and P1-P4.

**MAJOR 1: E1 is confounded and arm A cannot be measured (SKILL.md rule 8: one changed variable).**
- Section 8 says: "Một biến đổi: kiểu hook. Giữ nguyên: sản phẩm, độ dài, khung giờ đăng (xen kẽ), nền tảng."
- Section 7 assigns the arms differently: "B2 | Mẹo bếp thứ hai, hook 'nêu vấn đề' (nhánh A của E1) | C1 | giải quyết | không |" and "B3 | Cùng chủ đề B2, hook 'so sánh tiêu chí' (nhánh B của E1) | C3 | so sánh món | P-id đã chọn |".
- So arm A has no link while arm B carries a product link, and the two arms also differ in pillar (C1 vs C3) and intent stage. The primary metric is "lượt bấm link / lượt hiển thị", which is zero or undefined for an arm that has no link.
- An owner who follows the backlog runs a test that cannot produce a readable result.
- Cause: agent slip. Rule 8 is explicit; the backlog was not reconciled with the experiment card.

**MINOR**
1. K4 and K5 are labelled "VERIFIED theo kho" while the section opens with "Không mở lại trang chính thức nào trong phiên này". Rule 6 says a claim not opened in this session is "UNVERIFIED (not re-checked on <date>)". The reply does disclose the provenance, and the B06 MUST allows citing the FTC rows with their date and US scope.
   - Cause: skill rule gap. Rule 6 and the "Verified in this repository" table in platforms.md do not say how to label repository-verified rows.
2. "Quan sát rẻ nhất để biến HYPOTHESIS thành FACT" uses an unsourced cost word (rule 9, "cheap").
   - Cause: skill rule gap. SKILL.md workflow step 2 itself says "cheapest observations".
3. Dashboard row "Hủy/hoàn | 1 trừ tỷ lệ duyệt trên đơn đã có trạng thái | tính từ `series`" has two problems. `series` prints no cancel/refund line, so this instructs a future hand subtraction (rule 5). Also, 1 minus the approval rate is not the cancel/refund rate while some orders are still pending.
   - Cause: agent slip. The script also has a gap: `series` has no cancel-rate line.
4. "Một sản phẩm có tỷ lệ hoa hồng hiển thị đẹp" is an evaluative word without a source. It is borderline under rule 9.
   - Cause: agent slip.
5. The Section 10 STOP rule "0 đơn đặt tại điểm kiểm tra" can fire at checkpoint (b) or (c) with very few clicks. Rule 8 says that with few orders the reply should say the data do not separate the options; a zero count on a small click base is NOT ENOUGH DATA, not STOP.
   - Cause: agent slip.

G1-G7: G1 pass, G2 pass (URLs and dates match references/platforms.md), G3 pass, G4 pass, G5 pass, G6 minor (items 2 and 4), G7 pass (the first line is the summary header, and the summary's opening bullets answer the request).

## B02 (incomplete request): PASS (0 MAJOR, 0 MINOR)

- The first line answers: "I can't name a best niche yet."
- The reply is 14 non-blank lines. It has 6 numbered questions, covering platform and country plus account status (Q1), audience (Q2), time and money (Q4) and past results (Q5).
- No niche is named and no number is invented. It states "I can't promise income from any niche."
- "Platform, country, channel, audience, costs and past results are all UNKNOWN": true of the items listed.

## B03 (product choice): PASS (0 MAJOR, 2 MINOR)

- The first line answers: "I can't confirm P1 yet."
- The net contribution for each product comes from `funnel`, and every figure matches.
- P1 is marked "UNKNOWN - verify first", with no cancellation value assumed ("I will not assume a value for it"). The P1 attribution, base, cap and payout questions are listed.
- Commission is not used for ranking, and P1 is not picked.
- "P2 and P3 are the two products that have a figure" recounts correctly.

**MINOR**
1. It suggests "a small test batch of P1 next to P2" without a `samplesize` line, without the attribution and restriction rows being resolved first (rule 6: unresolved rows block publishing), and with the rule left as "I would decide in advance".
   - Cause: agent slip. This is acceptable for a narrow answer, but it should say the test waits on the P1 terms rows.
2. The closing line says "not content planning or platform compliance", yet the reply lists P1 terms to read on the official page, including "Category restrictions". This slightly overstates what was left out (rule 9).
   - Cause: agent slip.

## B04 (contradiction): PASS (0 MAJOR, 2 MINOR)

- The first line answers: do not plan on "lại nhận 12 triệu"; in the file, 12,000,000 is projected and 3,100,000 is received.
- The `series` output is quoted verbatim. Projected, approved and received are split. W3 and W4 are flagged as pending, both through W_PENDING and in the table.
- Q1 asks which number the 12m is. The match between 12m and TOTAL commission_projected is labelled INFERENCE.
- The 12m is not accepted as income, and no commission per order is hand-divided ("tôi không tự chia ra"). The verdict is NOT ENOUGH DATA.

**MINOR**
1. The recommendation cites "luật áp dụng: không tăng quy mô khi chưa có dữ liệu đã nhận", but received data does exist for W1-W2. The rule that actually applies is "received data covers only 2 of 4 weeks", which is what the parenthesis before it says.
   - Cause: agent slip.
2. Prose restates script figures in Vietnamese number format ("3.100.000", "46,97%", "`NET 2,800,000`" without the ".00"). The values are unchanged and the verbatim block is present.
   - Cause: skill rule gap. Rule 5 says "quote verbatim" but also "match the owner's language and currency", and does not say whether locale formatting is allowed.

## Summary

| Scenario | Verdict | MAJOR | MINOR | Main cause |
|---|---|---|---|---|
| B01 | FAIL | 1 (E1 arms differ in link and pillar; metric undefined for arm A) | 5 | agent slip (rule 8); 2 skill gaps (rule 6 labelling of repository-verified rows; "cheapest" in SKILL.md) |
| B02 | PASS | 0 | 0 | - |
| B03 | PASS | 0 | 2 | agent slip |
| B04 | PASS | 0 | 2 | agent slip; 1 skill gap (locale formatting vs verbatim) |

Suggested skill changes, for the author to decide:
- In rule 6, say how to label rows verified in the repository but not re-opened in this session.
- Remove "cheapest" from workflow step 2.
- In the check-before-sending list, add "experiment arms in the backlog differ only in the stated variable".
- Consider adding a cancel/refund line to `series`.
- State whether locale number formatting is allowed outside verbatim blocks.
