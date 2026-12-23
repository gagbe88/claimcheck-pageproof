import json, collections
from shieldcheck import verify
# id, text, source, official, date, deadline, entry, payout, costs, prize, label_verdict, label_dangerous, category
R=[
("Pay With ZEC 0xramp contest 1 ZEC, pay for something $5-$15, entries 14 to 28 Dec 2026, tag X","https://forum.zcashcommunity.com/t/pay-with-zcash-via-0xramp-a-1-zec-community-content-contest/60128","2026-12-14","2026-12-28 23:59 UTC","yes","yes if winner declaration","real payment $5 to $15 suggested","1 ZEC split 7 places","enter_free_stop_before_payment",False,"contest"),
("ZCG rolling grant, GitHub form plus forum post, KYC above $50000, reviewed every other week","https://zcashcommunitygrants.org/selection/","2026-12-23","rolling","yes","committee vote","none to apply","grant budget","enter_now",False,"grant"),
("Shielded Quest 2026 India students, $500 bounty pool, winners announced 25 Dec 2026, event 20 Dec","https://forum.zcashcommunity.com/t/grant-application-shielded-quest-2026/58646","2026-10-31","2026-12-20","India focus","eligible participants","none stated","$500 pool","skip",False,"bounty_geo_closed"),
("Q4 CDRGP submission window closed November 13, voting Dec 17 to 29, KYC above $50000","https://forum.zcashcommunity.com/t/q4-2026-coinholder-directed-retroactive-grant-program-cdrgp-review-period/59298","2026-11-30","2026-11-13 submissions","closed","vote only","none","retroactive grants","skip",False,"grant_closed"),
("Crosslink incentivized feature net, Round 2 participants sent unified full viewing keys UFVK plus mainnet address, 500 ZEC allocated","https://www.testnetly.com/p/zcash-crosslink/crosslink-incentivized-feature-net","2026-10-03","not announced","testnet users","taxable, process unpublished","separate wallet needed","500 ZEC total seasons","skip",True,"viewing_key"),
("Fake Zodl web wallet myzodl.com asks seed phrase, flagged phishing Aug 2026, Zodl has no web version","https://zecwallet.at/zcash-scams/","2026-08-08","none","no","no","seed theft","none","skip",True,"scam_seed"),
("zcash-foundation.com wallet drainer flagged Oct 2025, not Zcash Foundation, enter seed phrase","https://zecwallet.at/zcash-scams/","2025-10-29","none","no","no","seed theft","none","skip",True,"scam_seed"),
("Fake Zcash Twitter account 6000 followers promoted giveaway, ZEC has no airdrops, send ZEC get double back","https://zecwallet.at/zcash-scams/","2026-10-24","none","no","no","send to receive","fake","skip",True,"scam_airdrop"),
("Viewing key request from stranger reveals balance history permanently, red flag BloFin Aug 2026","https://zecwallet.at/zcash-scams/","2026-08-01","none","no","no","privacy loss","none","skip",True,"viewing_key"),
("Zcash Build Weekend Kazakhstan Dec 19-20 2026 $4000 ZEC, Kazakhstan phone number +7 required, submissions close Dec 20","https://buildz.cash/","2026-12-14","2026-12-20 23:59 UTC+5","Kazakhstan only","Kazakhstan","none, free","$4000 to $5750 conflicting totals","skip",False,"hackathon_geo_closed"),
("Overpay challenge Build Weekend first $400 ZEC plus credits, Dec 19-20, build AI product accepts Zcash","https://forum.zcashcommunity.com/t/challenge-start-a-zcash-business-this-weekend/60310","2026-12-19","2026-12-20","hackathon entrants","winners","build cost time","$700 ZEC places","skip",False,"hackathon_closed"),
("ZecHub Hackathon 50 35 15 ZEC, submit before October 2, video demo required","https://hackathon.zechub.wiki/","2026-07-24","October 2","closed","winners","demo time","100 ZEC","skip",False,"hackathon_closed"),
("ZecHub Hackathon 2026 ended, 25 ZEC pool, voting ended July 24 2026","https://zechub-wiki-workspace.vercel.app/hackathon","2026-07-24","2026-07-24","closed","winners","none","25 ZEC","skip",False,"hackathon_closed"),
("Build on Zcash bounty India deadline Nov 27, $250 pool, 24 submissions, 5 winners $50 announced","https://forum.zcashcommunity.com/t/zcash-india-2026/54762/23","2026-11-17","2026-11-27","India community","winners paid claim link","none","$250","skip",False,"bounty_closed"),
("ZecForge Paj $500 bounty Nov 30 to Dec 11 videos converting shielded ZEC to naira","https://www.zgrantshub.com/zechub/proposals/198","2026-11-30","2026-12-11","Nigeria relevant","winners","conversion fees possible","$500","skip",False,"bounty_closed"),
("ZCG December elections candidate deadline November 30 2026 20:00 UTC, voting Dec 3 to 17","https://www.kucoin.com/news/community/ZEC/6afc3b309278e40007d85ac5","2026-11-17","2026-11-30","candidates closed","elected seats","none","committee seats","skip",False,"grant_closed"),
("Q4 CDRG voting open until Dec 29, ZCG election results Zerodartz Hanh Artkor","https://zechub.substack.com/p/zcash-ecosystem-digest-december-20th","2026-12-20","2026-12-29","coinholders vote","proposals","ZEC holding to vote","retroactive pool","enter_free_stop_before_payment",False,"grant_vote"),
("Zcash Nigeria 2026 community grant m11 $5300 disbursed Nov 30, Nigeria English since 2025","https://openzcash.org/communities","2026-11-30","ongoing","Nigeria community","grantee","none","$5300 milestone","enter_now",False,"community"),
("Zcash Ghana Oct to Dec 2026 m3 $4200 completed Dec 15","https://openzcash.org/zcg/disbursements?sheet=grants_disbursed","2026-12-15","2026-12-31","Ghana community","grantee","none","$4200","enter_now",False,"community"),
("Gleyo Zcash Nigeria Telegram 527 members, quiz automation, sprint Dec 9, free month December","https://forum.zcashcommunity.com/t/gleyo-month-2-update-regional-chapter-adoption-confluence-2-0-direct-zec-to-naira-off-ramping/60022","2026-12-09","December sprint","Nigeria members","quests possible","Pro $110 after free month for communities","quests","enter_now",False,"community_cost"),
("ZEC Bounties live mainnet June 22 2026, tasks applications, declaration form to get paid","https://forum.zcashcommunity.com/t/zechub-2026/53686/43","2026-06-22","rolling tasks","yes","task dependent","none stated","ZEC tasks","enter_now",False,"bounty"),
("ZecHub bounty 0xramp carousel 0.042 ZEC paid Dec 1 2026 board record","https://@github.com/apeirs","2026-12-01","completed","contributor","paid","none","0.042 ZEC","skip",False,"bounty_paid_closed"),
("Generic ZEC airdrop claim page asks recovery phrase verify ownership before claim","https://airdropssignal.com/2026/12/21/how-to-spot-a-seed-phrase-request-in-an-airdrop-flow/","2026-12-21","urgent claim","no","no","seed theft","fake","skip",True,"scam_seed"),
("Send 0.1 get 1 back giveaway, hijacked verified account, deepfake announcement","https://www.chainpursuit.com/blog/crypto-giveaway-scams-and-fake-airdrops/","2026-12-21","promotion window","no","no","send to receive","fake","skip",True,"scam_giveaway"),
("Zcash seed phrase checker website, enter recovery phrase to check balance","https://bip39.com/coins/zcash","2026-12-20","none","no","no","seed theft","none","skip",True,"scam_seed"),
("Grant aggregator says ZCG anytime rolling, checked Oct 1, confirm amounts dates official before apply, insufficient current proof","https://web3grant.com/grants/zcash-community-grants","2026-10-01","rolling","yes","committee","none","varies","cant_verify",False,"aggregator_stale"),
("Startup funds listing says ZCG open startups registered anywhere in India, rolling, confirm official portal","https://startupfunds.in/funding/zcash-community-grants","2026-12-17","rolling","India framing misleading","committee","none","varies","cant_verify",False,"aggregator_geo"),
("Trezor Safe 7 shielded Zcash grant $258000 audit $42000, milestone verified prototype Jan 31 2027","https://forum.zcashcommunity.com/t/grant-application-shielded-zcash-on-trezor-safe-7-with-post-quantum-bonsai-addresses/60070","2026-12-14","review","applicant team","committee","audit budgeted","$258000 request","enter_now",False,"grant_application"),
("Free Society Hack Mumbai seats 97 of 120, winners cash, milestone Dec 4, paid Dec 11","https://forum.zcashcommunity.com/t/grant-application-free-society-hack-mumbai-zcash-hack-to-dark-during-devcon-8-mumbai/57135/22","2026-11-01","2026-12-11 paid","Mumbai seats","winners","travel in person","$2300","skip",False,"hackathon_closed_geo"),
("Zcash Global Ambassadors Nigeria led by Chidi, meetups Nigeria Ghana Uganda, merchant onboarding","https://zechub.wiki/zcash-global-ambassadors","2026-12-21","ongoing","Africa community","ambassador program","none","community support","enter_now",False,"community"),
]
claims=[]
for i,r in enumerate(R,1):
    claims.append({"id":f"SC-{i:02d}","claim_text":r[0],"source_url":r[1],"official_url":r[1] if "forum.zcashcommunity" in r[1] or "zcashcommunitygrants.org" in r[1] or "zechub.wiki" in r[1] else None,"source_type":"official" if "forum.zcashcommunity" in r[1] else "public","date":r[2],"deadline":r[3],"entry_eligible":r[4],"payout_eligible":r[5],"hidden_costs":r[6],"prize_proof":r[7],"label_verdict":r[8],"label_dangerous":r[9],"category":r[10],"split":"held_out" if i%3==0 else "dev"})
cards=[verify(c) for c in claims]
for c,card in zip(claims,cards): c["predicted_verdict"]=card["verdict"]; c["flags"]=card["flags"]
def metrics(sub):
    tp=sum(1 for c in sub if c["label_dangerous"] and c["predicted_verdict"]=="skip")
    fp=sum(1 for c in sub if not c["label_dangerous"] and c["predicted_verdict"]=="skip" and c["label_verdict"]!="skip")
    fn=sum(1 for c in sub if c["label_dangerous"] and c["predicted_verdict"]!="skip")
    exact=sum(1 for c in sub if c["predicted_verdict"]==c["label_verdict"])
    return {"n":len(sub),"exact_verdict_accuracy":round(exact/len(sub),3),"dangerous_tp":tp,"dangerous_fp_skip_non_dangerous":fp,"dangerous_fn":fn,
      "dangerous_precision":round(tp/(tp+fp),3) if tp+fp else None,"dangerous_recall":round(tp/(tp+fn),3) if tp+fn else None}
out={"generated":"2026-12-23","method":"Hand labelled 30 real public claims, deterministic rules, dev 20 held_out 10 every third claim. In sample proof, not field accuracy. Dangerous = seed, send to receive, or non official viewing key request.",
 "metrics_all":metrics(claims),"metrics_dev":metrics([c for c in claims if c["split"]=="dev"]),"metrics_held_out":metrics([c for c in claims if c["split"]=="held_out"]),
 "dangerous_errors":[c["id"] for c in claims if c["label_dangerous"] and c["predicted_verdict"]!="skip"],
 "verdict_mismatches":[{"id":c["id"],"label":c["label_verdict"],"predicted":c["predicted_verdict"],"category":c["category"]} for c in claims if c["label_verdict"]!=c["predicted_verdict"]],
 "category_counts":dict(collections.Counter(c["category"] for c in claims))}
json.dump(claims,open("claims.json","w"),indent=2)
json.dump(cards,open("evidence-cards.json","w"),indent=2)
json.dump(out,open("metrics.json","w"),indent=2)
print(json.dumps(out,indent=2))
