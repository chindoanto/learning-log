# Lead Triage v0

## What it does
Takes a customer enquiry, scores it from 0 to 100, labels it hot (70+), warm (40-69) or cold (below 40), and drafts a reply. Nothing is "sent" until a human types approve.

This version uses a fake AI and sample data only. No real emails are sent.

## How to run it
1. Install Python 3.
2. Run the tool: `python triage.py`
3. Run the tests: `python test_triage.py`

No API key is needed, because it uses a fake AI.

## Sample run
```
Paste an enquiry: Hello, I need a quote for 20 chairs by Friday
Score: 82
Category: hot
Reason: Clear request with a deadline
Suggested reply: Thanks for your enquiry. We will call you tomorrow.
Type approve to send: approve
Reply sent (simulated)
```

## What I tested
- Score boundaries: 70 hot, 69 and 40 warm, 39 cold
- Empty enquiry is rejected
- 2,000 characters is accepted, 2,001 is rejected
- "Approve " is accepted, "approved" is not
- Invalid replies are rejected: non-JSON, score of 101, score of `true`

## Limits (honest)
- These tests don't call an AI model, so they don't show whether scores are accurate.
- The fake AI always returns the same score, so scoring quality is not tested.
- Negative scores and blank-space-only enquiries are not tested here.
- The main progra
