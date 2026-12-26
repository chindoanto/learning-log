# Lead Triage v0

## What it does
Takes a customer enquiry and scores it from 0 to 100.
Labels the lead hot (70+), warm (40–69) or cold (below 40).
Checks the input and the reply, and includes an approval check.

## How to run it
1. Install Python 3.
2. Run the tests: `python test_triage.py`

## Sample run
To be added.

## What I tested
- Score boundaries: 70 hot, 69 and 40 warm, 39 cold
- Empty enquiry is rejected
- 2,000 characters is accepted, 2,001 is rejected
- "Approve " is accepted, "approved" is not
- Invalid replies are rejected: non-JSON, score of 101, score of `true`

## Limits (honest)
- These tests don't call an AI model, so they don't show whether scores are accurate.
- Negative scores and blank-space-only enquiries are not tested here.

## Next steps
- Add tests for those missing cases.
- Test with realistic sample enquiries.
