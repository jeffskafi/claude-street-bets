# How to review a paper strategy

The most useful question after a winning case is often “What would the alternative have done with the same information?” This guide uses fictional examples throughout.

## Separate the decisions

Write down your rules, costs and comparison before viewing outcomes. Give the rule set a version. Keep the original record when you change a rule.

| Question | What to hold fixed | What to compare |
| --- | --- | --- |
| Did the screen help? | All eligible observations at the same cutoff | Apply the screen or leave it out. Include rejected opportunities. |
| Did the exit help? | The same hypothetical entry and quantity | Apply the chosen exit or keep the original position through the comparison point. |
| Did the strategy fit the budget? | One starting balance per alternative | Replay in time order, reserving capital until it is actually released. |

A price can cross a boundary during the session and finish on the other side. If you forecast a touch, record the observation interval and path coverage. A closing price alone can settle a close-based question but may leave a touch unresolved.

## Keep the missing cases

[The example journal](example.csv) has eight decisions. One was a deliberate pass, one lacked required data and one attempt never filled. Five had a simulated fill. Case D1 has no closing debit, leaving four complete comparisons across three groups. A missing buyback price is unknown. Setting it to zero would manufacture a profitable exit.

At the decision cutoff, save what you knew and when you received it. Record prices, units and available size. For a spread, a difference between individual leg quotes is a pricing estimate. The combined order might never have filled there. Preserve the execution assumption and any later supporting observation separately.

## Reproduce the comparison

For case A1, the opening credit is $0.90 per share on one 100-share spread. The higher put has a $50 strike and the lower put a $47 strike. This bounds the expiration payout at $3 per share in the simplified model.

- At the early checkpoint, the simulated buyback is $0.45. The result is ($0.90 − $0.45) × 100 − $2 = **+$43**.
- At expiration the underlying is $48.50. The short put is $1.50 in the money and the long put has zero intrinsic value. The result is ($0.90 − $1.50) × 100 − $2 = **−$62**.
- The early exit improved this case by **$105**. A2 illustrates the opposite outcome.

| Case | Group | Early close | Hold | Early minus hold |
| --- | --- | ---: | ---: | ---: |
| A1 | A | +$43 | −$62 | +$105 |
| A2 | A | +$18 | +$133 | −$115 |
| B1 | B | +$24 | +$32 | −$8 |
| C1 | C | −$78 | −$278 | +$200 |
| **Total** | **3 groups** | **+$7** | **−$175** | **+$182** |

Three early exits made money. Charging just $3 more per early round trip changes the result from **+$7 to −$5**. Removing the best early group, A, leaves **−$54**. And C1 alone contributes more than the entire early-exit advantage. Without C1, the advantage becomes **−$18**.

These totals compare individual cases. Groups can share market moves, positions may overlap, and the same capital might be needed twice. An account simulation would require timestamps, cash flows and capital reservations. None of these examples estimates a repeatable return.

## Use your own paper journal

Copy [journal.csv](journal.csv) to a private location. The CSV is a compact export for **one standard put credit spread per case**. Keep your full session record separately. The calculator assumes a multiplier of 100, constant scenario costs, no early assignment and no financing. Use another model if those assumptions do not fit.

| Column | What to enter |
| --- | --- |
| `case_id` | Unique anonymous identifier such as `A1`. A second check of the same case stays on the same row. |
| `group_id` | Shared event or period label, such as `A`. Related cases get the same label. |
| `status` | `FILLED` for a modeled paper fill, `PASS` for a deliberate rejection, `INSUFFICIENT_DATA` for unknown inputs, or `UNFILLED` for a confirmed miss. Keep pending attempts in the session until resolved. |
| `short_strike`, `long_strike` | Higher strike sold and lower strike bought, both positive. |
| `credit` | Opening package credit per share, positive and below the width. |
| `close_debit` | Hypothetical package buyback per share from zero through the width. Leave blank if unknown. |
| `expiry_spot` | Underlying price at expiration. Leave blank if unknown. |
| `cost_usd` | Total dollars charged to each alternative, including entry. Enter 0 only if intentionally modeling zero costs. |

Leave numeric fields empty unless the case is `FILLED`. The report excludes incomplete pairs from both totals. It reports their count so you can assess how much evidence is missing. Use decimals without currency signs or thousands separators.

From the downloaded repository, run the example and then your copy. The extra cost applies only to the early path, once per complete case.

```sh
python3 audit.py example.csv --extra-cost 3
python3 audit.py ../my-paper-journal.csv
```

## Ask ChatGPT for a second look

Attach your session in a new chat and ask for an independent check.

> Recompute each outcome from the original inputs. List any missing or conflicting observations. Flag hindsight, reused cases, inconsistent costs, overlapping capital and unverified fills. Show what changes if the best group is removed. Which observation would most clearly weaken the conclusion? Keep the original rules unchanged.

For a new test, write down the comparison and reserve fresh cases before looking at their results. Preserve failed experiments too. Selecting the best result from many variations can make chance look like skill.
