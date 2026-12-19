"""Offline, one-lot put credit spread comparisons. All fills are hypothetical."""

import argparse
import csv
import re
from collections import Counter, defaultdict
from decimal import Decimal

HEADER = [
    "case_id", "group_id", "status", "short_strike", "long_strike",
    "credit", "close_debit", "expiry_spot", "cost_usd",
]
STATUSES = ("FILLED", "PASS", "INSUFFICIENT_DATA", "UNFILLED")
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,39}")


def number(value, field, places=4):
    """Allow unsigned plain decimals. Four price places give exact cents at 100x."""
    if value.startswith("."):
        value = "0" + value
    if not re.fullmatch(rf"[0-9]{{1,10}}(?:\.[0-9]{{1,{places}}})?", value):
        raise ValueError(f"invalid {field} (use nonnegative decimals with up to {places} places)")
    return Decimal(value)


def payoff(fields):
    short, long, credit, close, spot, cost = fields
    short = number(short, "short_strike")
    long = number(long, "long_strike")
    credit = number(credit, "credit")
    cost = number(cost, "cost_usd", 2)
    width = short - long
    if not 0 < long < short or not 0 < credit < width:
        raise ValueError("require short > long > 0 and credit strictly between zero and width")
    debit = number(close, "close_debit") if close else None
    expiry = number(spot, "expiry_spot") if spot else None
    if debit is not None and debit > width:
        raise ValueError("close_debit above width falls outside this simplified model")
    if debit is None or expiry is None:
        return None
    intrinsic = min(width, max(0, short - expiry))
    return (credit - debit) * 100 - cost, (credit - intrinsic) * 100 - cost


def report(stream, extra_cost="0"):
    extra = number(extra_cost, "--extra-cost", 2)
    reader = csv.reader(stream, strict=True)
    if next(reader, None) != HEADER:
        raise ValueError("expected the exact journal.csv header")
    seen, counts, pending, pairs = set(), Counter(), [], []
    for row in reader:
        if not row:
            continue
        try:
            if len(row) != len(HEADER):
                raise ValueError("wrong field count")
            case, group, status, *fields = row
            if not ID.fullmatch(case) or not ID.fullmatch(group):
                raise ValueError("invalid case_id or group_id")
            if case in seen:
                raise ValueError("duplicate case_id")
            seen.add(case)
            if status not in STATUSES:
                raise ValueError("unknown status")
            counts[status] += 1
            if status != "FILLED":
                if any(fields):
                    raise ValueError("leave all numeric fields blank unless FILLED")
                continue
            outcome = payoff(fields)
            if outcome is None:
                missing = [name for name, value in zip(HEADER[6:8], fields[3:5]) if not value]
                pending.append(f"{case} missing {', '.join(missing)}")
            else:
                pairs.append((case, group, *outcome))
        except ValueError as exc:
            raise ValueError(f"line {reader.line_num} — {exc}") from exc

    lines = [
        "Synthetic paper scenarios · one spread per case · all results conditional",
        f"{len(seen)} decisions  |  " + "  ".join(f"{s} {counts[s]}" for s in STATUSES),
        f"Complete pairs {len(pairs)}/{counts['FILLED']} fills  |  Unpaired {len(pending)}",
        *pending,
    ]
    if not pairs:
        return "\n".join(lines + ["No complete pairs to score."])

    lines.extend(["", "Complete pairs only · USD after costs", "Case  Group  Early  Hold  Early minus hold"])
    groups = defaultdict(Decimal)
    early_total = hold_total = Decimal(0)
    early_wins = hold_wins = 0
    for case, group, early, hold in pairs:
        lines.append(f"{case}  {group}  {early:+.2f}  {hold:+.2f}  {early - hold:+.2f}")
        groups[group] += early
        early_total += early
        hold_total += hold
        early_wins += early > 0
        hold_wins += hold > 0
    best = max(groups, key=groups.get)
    n = len(pairs)
    lines.extend([
        f"Groups {len(groups)}  |  Net wins  early {early_wins}/{n}  hold {hold_wins}/{n}",
        f"Early {early_total:+.2f}  |  Hold {hold_total:+.2f}  |  Difference {early_total - hold_total:+.2f}",
        f"Early excluding best group ({best}) {early_total - groups[best]:+.2f}"
        if len(groups) > 1 else "Early excluding best group unavailable with one group.",
        f"Early with {extra:.2f} extra USD per round trip {early_total - extra * n:+.2f}",
        "Sums compare cases. They do not model portfolio returns or assignment.",
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("journal", help="CSV using the journal.csv header")
    parser.add_argument("--extra-cost", default="0", help="extra USD per hypothetical early round trip")
    args = parser.parse_args()
    try:
        with open(args.journal, encoding="utf-8-sig", newline="") as stream:
            print(report(stream, args.extra_cost))
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
