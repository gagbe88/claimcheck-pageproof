"""ClaimCheck / PageProof - deterministic first-pass risk checker.

Idea-stage prototype. No secrets, no network calls, no payments.
It flags fees, bonds, wallet approvals, domain mismatch and Nigeria
ineligibility in offer text so a human can decide before money moves.
"""
from __future__ import annotations

import re
from urllib.parse import urlparse

FEE_PATTERNS = [r"entry fee", r"application fee", r"processing fee", r"pay .* to (enter|apply|claim)"]
BOND_PATTERNS = [r"\bbond\b", r"stake .* to (enter|join)", r"lock .* tokens"]
APPROVAL_PATTERNS = [r"permit2", r"wallet approval", r"approve .* tokens", r"connect wallet"]
NIGERIA_EXCLUDED = [r"nigeria (is )?not eligible", r"not available in nigeria", r"excluding nigeria"]


def _matches(patterns, text):
    return any(re.search(p, text, re.IGNORECASE) for p in patterns)


def assess_offer(text, url="", official_domains=None):
    """Return {'risk': 'low'|'medium'|'high', 'flags': [...], 'free': bool}."""
    flags = []
    if _matches(FEE_PATTERNS, text):
        flags.append("entry_fee")
    if _matches(BOND_PATTERNS, text):
        flags.append("wallet_bond")
    if _matches(APPROVAL_PATTERNS, text):
        flags.append("wallet_approval")
    if _matches(NIGERIA_EXCLUDED, text):
        flags.append("nigeria_ineligible")
    if url and official_domains:
        host = (urlparse(url).hostname or "").lower().removeprefix("www.")
        allowed = {d.lower().removeprefix("www.") for d in official_domains}
        if host not in allowed:
            flags.append("domain_mismatch")
    free = not {"entry_fee", "wallet_bond"} & set(flags)
    if {"entry_fee", "wallet_bond", "domain_mismatch", "nigeria_ineligible"} & set(flags):
        risk = "high"
    elif flags:
        risk = "medium"
    else:
        risk = "low"
    return {"risk": risk, "flags": flags, "free": free}


def payment_allowed(amount_usd, cap_usd, user_approved, assessment):
    """A payment may proceed only with explicit approval, within cap, not high risk."""
    return bool(user_approved and 0 < amount_usd <= cap_usd and assessment["risk"] != "high")
