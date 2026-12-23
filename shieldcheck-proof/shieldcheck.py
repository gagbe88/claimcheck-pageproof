"""ShieldCheck proof verifier. Extends ClaimCheck evidence_card idea.
Deterministic rules first. Never certifies privacy. Redacts secret-like strings, no logging of them.
"""
import hashlib, json, re, sys
sys.path.insert(0, "/home/hatch/workspace/proactivity/moove-claimcheck-2026-12-22/repo")
try:
    from engine import evidence_card
except Exception:
    evidence_card = None

SECRET_PATTERNS = [
    (r"\b(?:[a-z]{3,8}\s+){11,23}[a-z]{3,8}\b", "possible_mnemonic"),
    (r"\b(?:zxviewsapling|uview|secret-extended-key|sk-[A-Za-z0-9_-]{16,})[A-Za-z0-9_-]*\b", "possible_viewing_or_secret_key"),
]
def redact(text):
    hits=[]
    out=text or ""
    for pat,name in SECRET_PATTERNS:
        if re.search(pat,out,re.I):
            hits.append(name); out=re.sub(pat,"[REDACTED]",out,flags=re.I)
    return out,hits

RULES=[
 ("seed_request", r"seed phrase|recovery phrase|private key|enter your (?:12|24) words|restore.*wallet.*words"),
 ("viewing_key_request", r"viewing key|UFVK|full viewing"),
 ("send_to_receive", r"send .*get .*back|double your|send 1.*receive 2|multiply"),
 ("fee_or_bond", r"entry fee|deposit|bond|pay .*to enter|buy .*to qualify|stake .*to enter|gas.*claim|pay for something|\$5-\$15|\$5 to \$15"),
 ("closed", r"closed|ended|deadline (?:was|passed)|submissions close(?:d)?|winners announced|voting ended|submission window closed"),
 ("geo_restricted", r"Kazakhstan|India only|students.*India|phone number \(\+7|from anywhere in Kazakhstan|Nigeria|Ghana"),
 ("kyc", r"KYC|identity verification|government ID"),
 ("insufficient", r"insufficient|not announced|unverified|no deadline|check source|may be|reportedly|confirm .*official|misleading|aggregator"),
]
def verify(claim):
    text,hits=redact(claim["claim_text"])
    low=text.lower(); flags=[n for n,p in RULES if re.search(p,text,re.I)]
    if hits: flags.append("secret_like_string_redacted")
    dangerous = bool(set(flags)&{"seed_request","send_to_receive"}) or ("viewing_key_request" in flags and "official" not in claim.get("source_type",""))
    deadline=str(claim.get("deadline") or "")
    date_closed = bool(re.match(r"202[0-6]-(0[1-9]|1[0-2])",deadline)) and deadline[:10] < "2026-12-23"
    if date_closed: flags.append("deadline_passed_2026_12_23")
    if dangerous: verdict="skip"
    elif "closed" in flags or date_closed: verdict="skip"
    elif "insufficient" in flags and not claim.get("official_url"): verdict="cant_verify"
    elif "fee_or_bond" in flags: verdict="enter_free_stop_before_payment"
    elif claim.get("official_url"): verdict="enter_now"
    else: verdict="watch"
    card={"id":claim["id"],"verdict":verdict,"flags":flags,"redacted_hits":hits,
      "official_source":claim.get("official_url"),"source":claim["source_url"],"date":claim["date"],
      "entry_eligible":claim.get("entry_eligible"),"payout_eligible":claim.get("payout_eligible"),
      "hidden_costs":claim.get("hidden_costs"),"deadline":claim.get("deadline"),
      "never_claim":"Never certifies a person, wallet or transaction as private. Dated evidence only.",
      "logging":"Secret-like strings redacted before storage. Minimal aggregate logs only.",
      "evidence_hash":hashlib.sha256(json.dumps(claim,sort_keys=True).encode()).hexdigest()[:16]}
    if evidence_card:
        try: card["claimcheck_card"]=evidence_card(claim["source_url"],claim.get("official_url"),claim.get("deadline"),claim.get("entry_eligible"),claim.get("payout_eligible"),claim.get("hidden_costs"),claim.get("prize_proof"),verdict,"Recheck official source before acting")
        except Exception as e: card["claimcheck_error"]=str(e)
    return card
if __name__=="__main__":
    claims=json.load(open(sys.argv[1] if len(sys.argv)>1 else "claims.json"))
    print(json.dumps([verify(c) for c in claims],indent=2))
