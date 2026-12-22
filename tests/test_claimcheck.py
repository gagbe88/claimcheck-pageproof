import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from claimcheck import assess_offer, payment_allowed


def test_free_official_offer_is_low_risk():
    result = assess_offer(
        "Free to apply. Open to Nigeria.",
        url="https://www.moove.xyz/blog/program",
        official_domains=["moove.xyz"],
    )
    assert result == {"risk": "low", "flags": [], "free": True}


def test_bond_and_entry_fee_are_high_risk_and_not_free():
    result = assess_offer(
        "Lock a 100000 token bond and pay a 10000 token entry fee. Permit2 wallet approval required."
    )
    assert result["risk"] == "high"
    assert result["free"] is False
    assert {"entry_fee", "wallet_bond", "wallet_approval"} <= set(result["flags"])


def test_domain_mismatch_and_nigeria_exclusion_are_flagged():
    result = assess_offer(
        "Apply now. Nigeria is not eligible.",
        url="https://moove-xyz.example/apply",
        official_domains=["moove.xyz"],
    )
    assert result["risk"] == "high"
    assert {"domain_mismatch", "nigeria_ineligible"} <= set(result["flags"])


def test_payment_requires_approval_cap_and_safe_assessment():
    safe = assess_offer("Free to apply.")
    risky = assess_offer("Pay an entry fee to claim.")
    assert payment_allowed(2, 5, True, safe) is True
    assert payment_allowed(2, 5, False, safe) is False
    assert payment_allowed(10, 5, True, safe) is False
    assert payment_allowed(2, 5, True, risky) is False
