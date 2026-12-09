# OMNIS live repair demonstration

This small Python repository intentionally contains a faulty invoice calculator. It is demonstration source, not production billing software. No dependency beyond pytest is needed for its tests.

## Reproducible issue

A 200.00 invoice with a 10% discount currently returns 190.00. It should return 180.00. An empty invoice must stay 0.00, a 100% discount must return 0.00, and fractional percentages must work. Zero discount, quantity multiplication and invalid-discount validation must continue to work.

## Acceptance

Run the preserved `test_pricing.py` with pytest in the isolated OMNIS runner. Record the actual failing baseline, approve a source-backed repair plan, change only `pricing.py`, rerun the same tests, obtain independent review and export the resulting evidence. Do not edit the tests to make the repair pass. The faulty source remains on main until a separately approved repair is published.

The initial buggy calculation subtracts the numeric percentage directly from the subtotal. This description is intentional demo documentation; actual test results must come from execution, never from this README.
