# Lead Triage v0: Requirements

## Goal
Build a Python tool that scores customer enquiries and drafts replies for human approval.

## Context
- Used by one person in a terminal.
- Demo project using sample enquiries only.
- No real emails or messages are sent.

## Constraints
- Score must be a number between 0 and 100.
- Categories: hot (70-100), warm (40-69), cold (0-39).
- The code works out the category from the score. It never trusts the category returned by the AI.
- Return a score, category, reason and suggested reply.
- The API key must come from the environment variable LLM_API_KEY, never hardcoded.
- The AI must return strict JSON, which Python validates.
- If the score is missing or not a number from 0 to 100, show a friendly error.
- Only typing approve triggers a simulated send.
- Simulated sending prints "Reply sent (simulated)".

## Done when
1. A normal enquiry produces all four results.
2. Empty input shows "Please paste an enquiry." without crashing.
3. Typing anything other than approve sends nothing.
4. A score of exactly 70 is hot, and 69 is warm.
5. Gibberish such as "asdf qwer" still returns a result with a score below 40 and category cold.
6. An enquiry over 2,000 characters shows "Enquiry too long (max 2,000 characters)." and nothing is sent to the AI.
7. Invalid JSON from the AI shows a friendly error without crashing.
8. Approval shows "Reply sent (simulated)" and sends no real email.
