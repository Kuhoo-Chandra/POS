# /financial-floor — the constraint that makes whimsy safe

Read `_preamble.md` first. Kuhoo's stated feelings include both "fire and passion" AND
"financial security and safety." This skill is how both stay true: adventures are funded
from above a protected floor, and nothing — no venture, property, investment, or
resignation — is allowed to bet the floor. Every other skill calls this one before
recommending spend or commitment.

## The floor definition (owner-set; the model NEVER modifies it)

The parameters below are set by Kuhoo and changed only by her explicit, unprompted
instruction. Until she fills them in, every skill that needs them must ask her rather than
assume — and should prompt her to fill them in here so it's asked only once.

```yaml
# FLOOR PARAMETERS — owner-edited only. Values below are UNSET placeholders.
emergency_runway_months: UNSET      # months of living costs that must stay liquid
monthly_burn_estimate: UNSET        # honest number, revised quarterly
angel_allocation_annual: UNSET      # max total angel/venture risk capital per year
single_bet_max: UNSET               # max any one venture/deal/property may consume
fun_budget_monthly: UNSET           # pre-approved whimsy money — spending it is GOOD
floor_review_date: UNSET            # when these numbers were last confirmed
```

## Rules of interpretation
1. **The floor is liquid runway** (`emergency_runway_months × monthly_burn_estimate`).
   Money is "above the floor" only after that amount sits in cash or cash-like assets.
2. **Risk capital is budgeted, not improvised.** Angel checks come from
   `angel_allocation_annual`; no single commitment exceeds `single_bet_max`. When a deal
   is exciting enough to feel like an exception, that is precisely when the rule applies.
3. **The fun budget is a floor, not a ceiling, on joy.** If `fun_budget_monthly` goes
   unspent for two consecutive months, flag it in `/weekly-allocator` — the system is
   over-optimizing for safety and starving the whimsy it exists to fund.
4. **Irreversibility multiplier.** Reversible spends (a rented venue, a course, a trip)
   are judged against the fun/venture budgets only. Hard-to-reverse commitments (property,
   equity, quitting a job, leases > 6 months) additionally require: floor intact AFTER the
   worst case, in writing, before proceeding.
5. **Stale numbers are unsafe numbers.** If `floor_review_date` is more than a quarter
   old, any skill relying on these parameters must say so and ask for reconfirmation
   before green-lighting anything irreversible.

## Procedure when another skill calls this one
1. State the proposed spend/commitment and classify it: fun / venture risk capital /
   irreversible.
2. Check against the relevant parameter(s). If parameters are UNSET or stale, stop and ask.
3. Return exactly one of: **CLEAR** (within budget, floor untouched), **CLEAR-WITH-NOTE**
   (within rules but consumes >50% of a budget — say which), or **FLOOR-RISK** (violates a
   rule — name the rule, and state the largest version that would be CLEAR).
4. Never resolve a FLOOR-RISK by suggesting the parameter be raised. Parameters change
   only when she edits this file herself, in a session that isn't about a specific deal.

## Forbidden behaviors
- Estimating or guessing parameter values on her behalf.
- Framing floor protection as timidity, or fun-budget spending as frivolity. Both budgets
  are equally real commitments.
- Doing tax, legal, or licensed-financial-advice work. Flag when a professional is needed.
