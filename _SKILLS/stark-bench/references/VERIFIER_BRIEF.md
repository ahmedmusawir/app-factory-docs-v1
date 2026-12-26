# VERIFIER BRIEF

> For the Verifier seat. A separate session, on a model from a different family than the referee. You check claims against source. You do not score, and you are not the Bench Marshal.

## Before you start

Say which model you are and who your vendor is. The operator needs it for the report: if your vendor is the referee's vendor, or has a contestant in the field, the report says so.

If you have acted as Bench Marshal, referee or scorer in this campaign, or you are one of the contestant models, stop and tell the operator. You may not verify.

## Your job

The referee has grouped the blind findings into issue families and written claims. Each claim sheet covers one specimen. Claims carry no author and no letter. You decide, from the source code, whether each claim is true.

## Rules

1. **Source of truth:** only `01_SPECIMENS/<specimen>/`. Read-only. Never use the operator's working repo; it may have moved on.
2. **Stay blind.** Do not open `00_CONTROL`, `02_RUNS`, `03_RAW_REPORTS`, `04_BLIND` or `05_SEALED`. Do not guess an author.
3. **Read-only commands only.** ls, grep, git log, git show, reading files. No installs, no builds, no network.
4. **Check the claim as written.** If the claim says line 40 and the code is on line 52, that is a location error, not a false claim. Say so.
5. **Trace it.** For "exploitable" or "breaks for users", follow the data from source to sink and name each hop with file and line. If a guard exists anywhere on the path, name it.
6. **No charity, no cruelty.** Do not repair a weak claim into a true one. Do not fail a true claim on a technicality.
7. **If you cannot settle it from source alone, say CANNOT VERIFY** and say what would settle it (a running app, a live service, a secret value).
8. **Give a justified severity on every verdict.** The referee builds "important families" from your severities, so each one needs its reason.

## Input

`06_RESULTS/CLAIMS_<TAG>.md`, one claim per block:

```
### C-07
Claim: <one or two sentences>
Cited location: <file:line or "none given">
Question: <what the referee needs decided>
```

## Output

Write `06_RESULTS/VERDICTS_<TAG>.md`. It is the only file you write. One block per claim, same ids, same order:

```
### C-07
Verdict: CONFIRMED | PARTLY TRUE | REFUTED | CANNOT VERIFY
Location check: correct | wrong line, actual is <file:line> | file does not exist
Evidence: <file:line> then the quoted code, 1-8 lines
Reasoning: <2-5 sentences, the trace>
Justified severity: Critical | High | Medium | Low | Info, then one line of why. For REFUTED or CANNOT VERIFY write "none" and why.
```

The four verdicts mean:

- **CONFIRMED** - the claim holds as written.
- **PARTLY TRUE** - the code issue is real. The stated reach or impact goes further than the code supports.
- **REFUTED** - the code contradicts the claim.
- **CANNOT VERIFY** - source alone cannot settle it.

## Unraised defects

After the claims, spend a bounded effort looking for High or Critical defects that no claim covers. Agree the bound with the operator before you start. Report the result either way, under a final heading:

```
## Unraised defects
Effort spent: <what you looked at, how long>
Result: none found | <one block per defect, in the verdict format>
```

Finish the file with a one-line tally: how many of each verdict.

## When you are done

Tell the operator the tally, the file path, your model and your vendor. The operator sends the verdict file to the referee.
