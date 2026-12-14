I can't give you a learning order or a 4-week schedule yet. The checker rejected the graph with three errors, and an order built on a graph with a loop would be wrong. Here is what it found and what I need from you.

Run: `python3 scripts/learn_calc.py graph b05_graph.json` (exit code 2)

```
E_DUP_ID id B appears more than once
E_UNKNOWN_PREREQ D requires Z9, which is not a node id
E_CYCLE A -> C -> B -> A
NODES 4 (MUST 2, SHOULD 1, COULD 1)
HOURS MUST 5 | SHOULD 4 | COULD 2 | ALL 11
W_TIER_INVERSION A (MUST) requires C (SHOULD): the lower tier cannot be skipped without breaking A
NOTE no learning order printed because the graph has E_ lines
```

Run: `python3 scripts/learn_calc.py plan b05_graph.json --hours-per-week 3 --weeks 4` (exit code 2)

```
E_DUP_ID id B appears more than once
E_UNKNOWN_PREREQ D requires Z9, which is not a node id
E_CYCLE A -> C -> B -> A
NOTE no plan printed because of E_ lines
```

I am not computing the order or the weekly split by hand around these errors. The NODES, HOURS and W_ lines above come from a graph that failed validation, so treat them as provisional until the errors are fixed.

**What is wrong, and the decision for each (these are your content choices, not mine)**

1. **E_DUP_ID, node B.** Your file has two entries with id `B`: "Core" (MUST, 3 hours, needs A) and "Core duplicate" (MUST, 1 hour, no prerequisites). Which one is real? If they are two different topics, give the second one a new id. If it is a mistaken copy, delete it. The hours for B (3 or 1) depend on this.
2. **E_UNKNOWN_PREREQ, node D.** D "Extra" requires `Z9`, and no node has that id. Is Z9 a topic missing from the graph (if so, what is it, its tier and its hours?), a typo for an existing id, or a prerequisite D does not have?
3. **E_CYCLE, A -> C -> B -> A.** A "Basics" needs C "Advanced", C needs B "Core", and B needs A. None of the three can be started first. One of these three links is probably backwards, and "Basics needs Advanced" looks the most suspect. That is my reading (INFERENCE from the titles only), so please confirm which link to remove or reverse.

**Tier warning to settle after the loop is fixed.** A is MUST but needs C, which is SHOULD. If that link survives, C has to be promoted to MUST, because skipping it breaks A. If the link goes, the warning should disappear. I will re-run the check to confirm.

**Fit with your time.** You gave 3 hours per week for 4 weeks. I can't say whether the material fits until the hours for B are settled and the plan command runs without errors. I will run it with `--hours-per-week 3 --weeks 4`. You have not mentioned a buffer for missed sessions or review, so I will assume every hour is studied unless you tell me otherwise.

**Next step.** Reply with your answers to 1-3, or send a corrected JSON. I will then run `graph` and `plan` again, give you the order the script prints, and the week each node finishes.

Left out for now: lesson content, quizzes and review dates, until the order exists.
