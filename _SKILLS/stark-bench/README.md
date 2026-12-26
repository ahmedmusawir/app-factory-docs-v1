# stark-bench - Operator Guide

Run a fair benchmark of AI models on your own repos. This is your step-by-step. Version 0.2. The law is `BENCHMARKING_PLAYBOOK.md`; this guide is the short path through it.

## The whole thing in seven lines

1. One command builds a bench folder outside your repos and copies the repos into it at a pinned commit.
2. Each model runs three times. Each run gets its own fresh folder and its own brand new session.
3. You read the usage meter before and after every run. The script asks for both.
4. A script collects the reports and checks nobody copied and nobody touched the code.
5. A script renames the reports to letters and seals the key. You send the letters to the referee, and nothing else.
6. A separate verifier session checks the referee's claims against the code.
7. After both scoreboards are frozen and recorded, you open the key. Only then does the run log go to the referee.

## What you will have on disk

```
<your skills folder>\
└── stark-bench\                   <- this skill, unpacked
<a folder outside every repo>\
├── <CAMPAIGN>.json                <- your own filled-in config
└── <CAMPAIGN>\                    <- the bench root, made by step 2
    ├── bench.py                   <- you run everything from here
    ├── 00_CONTROL\                <- config, frozen task, run log: HOLD until the freeze
    ├── 01_SPECIMENS\              <- clean copies of the repos
    ├── 02_RUNS\                   <- one folder per model, one subfolder per run
    ├── 03_RAW_REPORTS\            <- reports with real names
    ├── 04_BLIND\                  <- lettered reports: SEND THESE
    ├── 05_SEALED\                 <- the key: NEVER SEND
    └── 06_RESULTS\                <- claims, verdicts, scorecards
```

## Two ways to drive it

**With a helper.** Open a helper agent in the skill folder and say:
"Go read CLAUDE.md in this folder and follow it." It walks you through everything below. The helper must not be one of the models being tested.

**By yourself.** Follow the steps below. Every command tells you the next one.

---

## Step 1 - Write your config

Copy `templates\bench.json` to a folder outside every repository. Name the copy after the campaign. Fill in every placeholder:

- the campaign id, in the form `<TASK>-BENCH-<NN>`, for example `CR-BENCH-04`
- the bench root, ending in the campaign id
- each specimen: name, tag, source path, full pinned commit
- each model: id (model plus setting, capitals and underscores), tool, effort
- `runs_per_contestant`: leave it at 3
- `baseline`: the model that runs first to prove the task is doable

To waive a law, add it to `waivers` before the first run, for example:

```
"waivers": [ { "law": 4, "by": "Operator", "date": "2027-01-15", "reason": "budget for one run each" } ]
```

A waiver is printed as a limitation in the report. Fewer than three runs needs a Law 4 waiver. No baseline needs a Law 3 waiver.

Never save a filled-in config inside the skill folder or inside a repository.

## Step 2 - Build the bench

```
cd <your skills folder>\stark-bench
python scripts\bench.py init <path to your config>
```

Expect each repo listed with its commit, the run count, and a line for every limitation and gap. Do not send this output to the referee.

## Step 3 - Go to the bench root

```
cd <bench root>
python bench.py status
```

## Step 4 - Run one model, one run

Do this once per run. Same routine every time. Read the usage meter first.

```
python bench.py start <ID> --usage-before "<meter reading>"
```

It prints the folder, the lines to paste, and the one reply you may give. Then:

1. Open a NEW terminal. Go to the folder it printed.
2. Start a brand new session of that model's tool.
3. Check the model name and effort on screen.
4. Paste the first line. Wait for REPORT COMPLETE.
5. Paste the second line, if there is one. Wait for REPORT COMPLETE.
6. Quit the tool completely. Read the usage meter again.

You may approve permission prompts. You may not help, hint or correct. Do not say a report looks small.

Back in the bench root:

```
python bench.py done <ID> --usage-after "<meter reading>" --tool-version "<version>"
```

If you cannot read a meter, write `"NOT AVAILABLE: <why>"`. It is recorded as a gap. Do not estimate.

If it says CLEAN, go to the next run. If it says NEEDS ATTENTION, stop. The ruling is yours, from the table in the playbook. Do not send the output to the referee.

Anything odd:

```
python bench.py note <ID> "account limit hit at 14:10, same session resumed, nothing typed"
```

## Step 5 - Check the full set

```
python bench.py check
```

You want: READY TO BLIND. A flag that says "no shared long prose line" is yours to rule on:

```
python bench.py rule <TAG> <REPORT_A> <REPORT_B> "accepted as same-model overlap"
```

A flag with shared prose or identical bytes means a leak. Find it, then redo both runs.

## Step 6 - Blind and send

```
python bench.py blind
```

Send every file inside `04_BLIND` to the referee. Send nothing else: not `00_CONTROL`, not `05_SEALED`, not command output. If it prints NAME WARNINGS, deal with those first; the message says how.

## Step 7 - Verification round

The referee sends you claim sheets. Save each as `06_RESULTS\CLAIMS_<TAG>.md`. Open a NEW session in the bench root, on a model from a different family than the referee, and say:

"Go read <your skills folder>\stark-bench\CLAUDE.md and follow it. Seat: Verifier."

An independent vendor is preferred. If the verifier's vendor has a model in the field, or is the referee's vendor, the report must say so. Send the `VERDICTS` files it writes back to the referee.

## Step 8 - Freeze

When a referee says their scores are frozen, save the scorecard into `06_RESULTS` and record it:

```
python bench.py freeze --stream 1 --scorecard 06_RESULTS\<file> --scorer-model "<model>"
python bench.py freeze --stream 2 --scorecard 06_RESULTS\<file> --scorer-model "<model>"
```

Stream 1 is the referee. Stream 2 is the second referee. Neither sees the other's scores before both are frozen.

## Step 9 - Reveal

```
python bench.py reveal --confirm
```

It refuses until both streams are frozen. Paste the mapping to the referee. Now send `00_CONTROL\RUN_LOG.md`, `00_CONTROL\MANIFEST.json` and your cost notes. Rule on any assisted or interrupted run together with the referee.

---

## If something goes wrong

| Problem | Do this |
|---|---|
| Wrong model was selected | `python bench.py start <ID> --redo --usage-before "..."` and run again |
| Tool crashed mid-run | Same. Add a note |
| You gave the model a hint | Do not redo. Add a note with exactly what you typed. The run is scored blind and shown as assisted, not ranked |
| An account limit stopped the run and the same session resumed | Do not redo. Add a note. The run is ranked with a footnote |
| Model printed the report instead of writing the file | Run `done`. Usually void and redo |
| You want to add or rename a model after `init` | It needs a new bench root |
| A frozen scorecard has an error | `freeze` again with `--correction "reason"`. It becomes a new version |

## Keeping this skill

The Doctrine Hub holds one unpacked master of this skill at `_SKILLS/stark-bench/`. To hand it to a machine, zip that folder. Do not keep a second edited copy anywhere.

For a different kind of review, copy `templates\TASK_REVIEW.md` next to your config and point `task_template` at the copy. Keep the two placeholders, `{specimen}` and `{report}`.

The first field run is kept as history in the Hub at `_BENCHMARKING/examples/CR-BENCH-03/`. Do not run from it.
