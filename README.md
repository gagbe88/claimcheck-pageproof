# ClaimCheck / PageProof

An idea-stage verification agent that checks claims, offers and payment pages **before money moves** — built in public from Ilorin, Nigeria, by Collins Agbe ([@solcrypt3](https://x.com/solcrypt3)).

## Honest status (22 December 2026)

- **Stage:** idea / first prototype. This repository contains a small deterministic risk checker (`claimcheck.py`) and four tests. There is no live product, no users and no revenue yet — nothing here claims otherwise.
- **No secrets:** this repo contains no API keys, passwords, wallet keys or personal data beyond public handles. It makes no network calls and moves no money.
- Applied to the [Moove Developer Program](https://www.moove.xyz/blog/everything-you-need-to-know-about-moove-developer-program) on 22 Dec 2026 requesting US$5,000 in milestone-based funding. Approval is not guaranteed.

## Problem

Nigerian freelancers, creators and small online sellers regularly face fake grant, bounty, job and payment pages: lookalike domains, hidden entry fees, token bonds and wallet-approval traps. Checking each offer by hand is slow, and mistakes cost real money.

## What it will do

1. A user submits a link or screenshot of an offer.
2. The agent extracts the claim and checks: official domain, entry fees, bonds/staking, wallet approvals, deadline (converted to WAT), and eligibility for Nigeria.
3. It returns a plain-English risk report with evidence links.
4. Only if a legitimate paid check, API call or contributor payout is needed does it prepare a payment — capped, with explicit user approval and a receipt/audit log — settled via Moove Agentic Payments / Moove Handle.

## Current prototype

`claimcheck.py` provides:

- `assess_offer(text, url, official_domains)` → risk (`low`/`medium`/`high`), flags (`entry_fee`, `wallet_bond`, `wallet_approval`, `domain_mismatch`, `nigeria_ineligible`) and whether the offer is free.
- `payment_allowed(amount_usd, cap_usd, user_approved, assessment)` → a payment may proceed only with explicit approval, within cap, and never for a high-risk offer.

## Run the tests

```bash
python -m pytest tests/ -q
```

Four tests cover: a free official offer is low-risk; bond + entry fee + Permit2 approval is high-risk and not free; domain mismatch and Nigeria exclusion are flagged; payments require approval, a cap and a safe assessment.

## Roadmap (from Moove approval / API access)

- Weeks 1–2: link intake, domain/fee/bond/deadline extraction, risk-report UI, 20 sample offers.
- Weeks 3–4: Moove Agentic Payments integration, capped user-approved payment intents, receipts, demo video.
- Weeks 5–6: contributor evidence submissions, USDC payouts to Moove Handles, refund/void flow, safety limits.
- Weeks 7–8: closed beta with Nigerian freelancers/creators, public launch post, honest metrics report.

## Safety rules

- Free-entry only: ClaimCheck will never ask users to pay entry fees or post wallet bonds to "unlock" earnings.
- No payment without explicit user approval and a per-transaction cap.
- Evidence first: every verdict links to the official page it was checked against.
