# My private strategy

Make a copy **outside the repository**. Complete only what applies to your question. Attach the copy with “Run my rules.” A paragraph in your own words works too. Use fictional identifiers if you prefer. Never include broker credentials or account numbers.

## 1. What I want to test

- **Name and version**
- **Question** — What single claim should the comparison test?
- **Scope** — Screen only, paper entry, exit review or full replay?
- **Instrument and contract details** — Include units and any multiplier.
- **Decision time** — Session, cutoff, time zone and holiday treatment.
- **Permitted evidence** — Attached data only, named public sources or an explicitly authorized market-data connection.
- **When data expires** — Specify your own freshness rule. Say how to treat conflicting sources.

## 2. My decision rules

State what happens at equality. If multiple alternatives qualify, specify which one wins. Distinguish a failed condition from a value you could not observe.

| Rule ID | Exact condition or calculation | Required or preference | If false | If unknown |
| --- | --- | --- | --- | --- |
| R1 | | | | |
| R2 | | | | |
| R3 | | | | |

- **Logic** — Which conditions must all hold? Which are alternatives? Which take precedence?
- **Conflicts** — What should happen if two actions qualify at once?
- **No decision** — What information must be present before a conclusion is possible?

## 3. My paper execution model

Skip this section for a screen that only labels observations.

- **Entry** — How do I select the instrument and compute a price?
- **Fill evidence** — Which later observation, price, available quantity and time window count as a hypothetical fill? What makes an attempt unfilled?
- **Risk and quantity** — How do I size the case, handle existing exposure and prevent reuse of committed capital?
- **Costs** — Define fees, slippage and any carrying costs separately for each path. State whether each amount is per share, contract, spread or position.
- **Exit** — Define checkpoint, trigger, price source and fallback for unavailable evidence. Include any exercise or assignment assumptions.
- **Comparison** — What would I do instead with the same starting information and resources?

## 4. What to keep

- **Group** — Which cases share an event, expiry or other source of risk?
- **Review** — What result would weaken my hypothesis? What fresh observations will I reserve for the next test?
- **Output** — Specify what the session record should preserve and what should be omitted.

## Example of a complete screen

> Use only my fictional session data. At the end of each round, qualify an item if its final value is strictly above the previous round's final value **and** its count is at least 500. A known failure rules it out. Otherwise missing required data leaves the result unresolved. Screen only. No positions or pricing.
>
> For the first item, the prior value was 20, final value 21 and count 500. For the second item, the prior and final values were both 20 and count was 610. For the third item, the prior value was 20, final value 21 and the count was unavailable.

Expected results in order are a match, a rejection at equality and an unresolved case. Delete this example before attaching your own rules. None of its values are defaults.
