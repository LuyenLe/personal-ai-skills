**Binary search: a way to find a value in a sorted list by repeatedly looking at the middle.**

Level I am assuming: FACT (you stated it): you know Python lists and loops. FACT: no algorithms yet. INFERENCE (from "lists"): you can read `xs[3]`. I explain `//` below instead of assuming it. If any of this is wrong, tell me and I will adjust.

**Step 1. The problem**
You have a list and want the position of a value. With lists and loops alone, you would write a loop that checks item 0, then item 1, then item 2, and so on. If the value sits at index 6, that is 7 looks.

Binary search works when the list is **sorted** (smallest to largest). Idea in one sentence: look at the middle item, and that one look lets you throw away half the list.

**Step 2. Why sorted matters**
Take `[3, 8, 12, 15, 21, 27, 34, 40, 46]` and the target 34. Look at the middle item, 21. Since the list is sorted, everything left of 21 is smaller than 21, so 34 cannot be there. The whole left half is discarded after one look. Without sorting, you could not make that claim.

**Step 3. Two markers**
Keep two index markers: `low` (first position still possible) and `high` (last position still possible). Start with `low = 0` and `high = 8` (the last index of this 9-item list). The middle position is `mid = (low + high) // 2`. The `//` operator divides and drops the fraction: `13 // 2` is `6`.

**Step 4. The rule, traced with numbers**
Target 34 in `[3, 8, 12, 15, 21, 27, 34, 40, 46]` (indices 0 to 8):

| look | low | high | mid | xs[mid] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 8 | (0+8)//2 = 4 | 21 | 21 < 34, so the target is to the right: `low = mid + 1 = 5` |
| 2 | 5 | 8 | (5+8)//2 = 6 | 34 | equal, so return index 6 |

Two looks, against 7 for the loop that starts at index 0. Why `mid + 1` and not `mid`? You already looked at `mid` and it was not the target, so it is removed from the candidates too. If `xs[mid]` is larger than the target, you move `high = mid - 1` instead.

**Step 5. As code**
```python
def binary_search(xs, target):
    low = 0
    high = len(xs) - 1
    while low <= high:
        mid = (low + high) // 2
        if xs[mid] == target:
            return mid
        elif xs[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1   # markers crossed: no candidates left
```
The loop runs while at least one candidate position remains (`low <= high`). Each pass either returns or shrinks the range.

**Step 6. A common wrong version**
The misconception to watch for is treating binary search as something that works on any list. Contrast case: `[21, 3, 40, 8]` (not sorted), target 8, which is at index 3.
- `low=0, high=3`, `mid=1`, `xs[1]=3`. 3 < 8, so `low=2`.
- `low=2, high=3`, `mid=2`, `xs[2]=40`. 40 > 8, so `high=1`.
- `low=2 > high=1`: the loop ends and the function returns `-1`, even though 8 is in the list.

The "discard half" move relied on sorted order, and here that order does not exist, so the wrong half was discarded.

**Check question (apply):** Using the sorted list from Step 4, `[3, 8, 12, 15, 21, 27, 34, 40, 46]`, search for the target **12**. Write the `low`, `high`, `mid` and `xs[mid]` for each look, and say what index is returned.

Send your trace and I will check it. Next step after that: how the number of looks relates to the length of the list.

Left out so far: duplicates in the list, searching for a position to insert into, and the recursive version.
