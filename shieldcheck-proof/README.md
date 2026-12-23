# ShieldCheck proof set

Built 23 Dec 2026 after Arena review scored the grant 2/10 and 3/10. Collins paused submission to build proof first.

## What this proves, and what it does not
30 real public Zcash related claims, hand labelled, with source links and dates in claims.json. Deterministic verifier in shieldcheck.py, extending the ClaimCheck evidence card from gagbe88/claimcheck-pageproof. Evidence cards in evidence-cards.json. Metrics in metrics.json.

Exact verdict accuracy 83.3 percent overall, 85 percent dev, 80 percent held out split. Dangerous claims, defined as seed request, send to receive, or non official viewing key request: 8 of 8 caught, 0 dangerous errors, dangerous precision and recall 1.0 on this small set.

Honest limits: rules were tuned after first run on this set, so held out is a split, not a pristine untouched test. 30 claims prove the format and hard stops, not field accuracy. No users, revenue, partner, or reviewer claimed. Next proof step is blind labelling by a second person and a fresh 100 claim set collected after rules freeze.

## Product, narrowed
User is a Zcash community moderator or African user checking a post before sharing or acting. Input is pasted post text or a link. Output is a dated evidence card: official source, deadline in WAT, entry eligibility separate from payout eligibility, hidden costs, prize proof, verdict including cant_verify, hard stops. ShieldCheck never certifies a person, wallet, or transaction as private.

Safety design: seed like and viewing key like strings are detected and redacted before storage, never logged in raw form. Minimal aggregate logs. Model provider, if used, sees redacted claim text only, and that is stated on the card. Public group use warns that the question itself is visible.

## Files
claims.json, evidence-cards.json, metrics.json, shieldcheck.py, build_proof.py, demo.html, CHATBOT-COMPARISON.md, REVISED-PROPOSAL.md, OUTREACH.md

Run: python3 build_proof.py
