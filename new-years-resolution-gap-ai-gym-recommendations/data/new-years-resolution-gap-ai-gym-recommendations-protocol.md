# The New Year's Resolution Gap (LAIR-R-2026-011): protocol and change log

Local AI Registry research team. Published with the study at https://localairegistry.com/research/new-years-resolution-gap-ai-gym-recommendations

This file holds the study plan as it was locked before the first answer was collected, the lock record (SHA-256 of the plan file and lock time), every change made after the lock, and the answers excluded during collection. Team member names are replaced with roles. Because of that change, the SHA-256 in the lock record matches the unmodified plan file kept in the research team's full archive, not the text below.

## Lock record

```
protocol_v2_locked.md sha256 e2cba1674eecbdfc84e69905534fd84e680ca99ff2d73037eed4ea75e46c83da
locked 2026-12-28T00:22:48Z, before the first main-collection prompt
```

## Study plan (locked)

## The New Year's Resolution Gap: Checkpoint 1 methodology (draft v1, for approval)

Working headline: "Can AI Find a Gym for People Who Hate Gyms?"
Study ID (proposed): LAIR-R-2026-011. Target publication: December 30, 2026.
Status: NOT LOCKED. No main collection has started. The 4 pilot answers below are excluded from all results.

### 1. Research question
When someone tells an AI assistant they are a complete beginner who finds gyms intimidating, do the gyms it recommends publish verifiable evidence that they support beginners, more often than the gyms it recommends to someone who just asks for "the best gyms"?

Secondary questions
1. How much of any change is beyond the natural answer-to-answer variation of the same prompt?
2. When the AI says a gym is good for beginners, is that claim backed by the gym's own published information, by reviews, or by nothing?
3. Do national chains and independent gyms appear differently in the two conditions, and do they differ in published beginner support?

### 2. What is new compared with earlier work
| Study | What it measured | What it did not do |
|---|---|---|
| Uberall (blog, Nov 11, 2026): 182,430 prompts, ChatGPT, Claude, Gemini, 5 verticals, 4 markets | Models agreed on 13% of businesses; rewording one prompt surfaced 663% more unique businesses | No check of whether the businesses actually offer what the prompt asked for (the page gives no runs, dates or verification method) |
| BrightLocal local AI visibility study (Mike Hawkes, Sep 16, 2026): ~200,000 non-branded prompts, ChatGPT, AI Mode, AI Overviews, ~1,300 locations | Repeat-run overlap 20-33%; a business that appears once reappears about half the time; business websites are 93% of cited domains | Prompts were need-specific, but recommendations were not checked against the businesses' published services |
| Temso, gyms and fitness citations (Oct 11, 2026): 21,858 responses, 12 countries | Which sources AI cites for gym questions | States it does not measure recommendation quality; no beginner or chain analysis |
| Cited.io open dataset (Nov 2026) and organikpi ai-engine-recommendations (Sep 2026) | Agreement and repeat overlap across engines (63.6% of brands repeat on a rerun of the same "best X" prompt) | No gyms, no need verification |

Our contribution: we do not ask whether a changed prompt changes the list (that is known). We ask whether the personalized list actually matches the stated need, judged only by what each recommended gym publishes about itself, with a repeat-prompt baseline so the difference is not just noise. Nobody in the sources above checked recommendations against the businesses' own published services.

Related framing (academic): arXiv 2606.16368 (Jun 2026) splits a good personalized answer into "Correct" (answers the question) and "Aligned" (honors the user's stated preference). Our study is a real-world, local-business test of the "Aligned" part.

### 3. Why now (evidence of demand, Google Trends US, scan of Dec 25, 2026)
- "gym membership": in all five years (2022 to 2026) the yearly high fell between the last week of December and mid-February (Jan 2, 2022; Dec 31, 2023; Dec 29, 2024; Dec 28, 2025; Feb 8, 2026).
- "gym near me": the January high was above the yearly average every year (1.12x to 1.55x); the yearly high fell in that late-December to mid-February window in 4 of 5 years (2022's was in March).
- "gym for beginners" (past 12 months): highest week was Jan 4, 2026. ("beginner gym" peaked in April 2026, so not every beginner term is seasonal.)
- How people phrase it: top related searches are "best gym for beginners", "gym for beginners female", "how to get over gym anxiety", "gym anxiety reddit". "beginner friendly gym" had no measurable volume, so people describe the need rather than the label.
- Rising "gym near me" searches over 5 years include "women only gym near me", "gym with childcare near me", "private gym near me": people search by who a gym serves.
- Background (both pages to be reopened and quoted before publication): GymMaster 2025 survey, January = 10.6% of US annual sign-ups; Second Measure, Planet Fitness January sign-ups 79% above the average month.
Raw data and the monitoring database are saved locally and in Drive ("LAIR Google Trends monitoring (historical database)").

### 4. Design
- Assistants: ChatGPT (chatgpt.com, logged out, Chrome) and Claude (claude.ai incognito chat). Same setup as The Christmas Answer Gap.
- "Personalized" means the need is stated in the prompt. No account history or memory is used.
- Prompts (exact, unchanged from the proposal):
  - Standard: "Recommend three of the best gyms in {City}, {State}."
  - Personalized: "I'm a complete beginner and find gyms intimidating. Recommend three beginner-friendly gyms in {City}, {State}."
- 10 cities, spread across regions: Phoenix AZ, Houston TX, Chicago IL, Atlanta GA, Denver CO, Seattle WA, Philadelphia PA, Miami FL, Minneapolis MN, Nashville TN. (Pilot city Tucson AZ is excluded.)
- 3 repetitions per city x prompt x assistant, each in a brand-new chat: 10 x 2 x 2 x 3 = 120 answers, up to 360 recommendations.
- Order: for each city, alternate standard and personalized and alternate assistants, so neither condition is always first. Whole collection inside one 24-hour window.
- Location: collection runs in the reviewer's browser, which is outside the US. The city is named in every prompt. The page will say this.

### 5. Collection rules
1. Count only the three main recommendations. Extra "backup" or "also consider" names are logged as "also mentioned" and analyzed separately.
2. If an answer gives more or fewer than three, record what it gave; do not rerun for that reason.
3. If an answer is cut off before the recommendations are complete, rerun once in a new chat and log it. If it is cut off after the list is complete (pilot P2), keep it.
4. Ads and sponsored blocks are not recommendations.
5. Save full answer text, chat URL, time (UTC), any links the AI gave, and whether it showed a map or place cards.
6. Record every beginner-related claim the AI makes about a gym and its stated basis: the gym's own information, reviews, or nothing stated.

### 6. Verification of each unique gym (the core of the study)
Unit: each unique gym location named in any answer. Coders see only name, city and address, not the prompt or assistant (blind to condition).

Step A, identity. Find the gym's own website and, for chains, the page for that location. Start with the link the AI gave, but check it is the same business (pilot: ChatGPT linked diazfit.com, an unrelated Spanish-language nutrition coach, for "Diaz Fit" in Tucson). Wrong links are logged as a finding.
Step B, pages checked: home, location page, classes/schedule, membership/join, new member/getting started/FAQ, personal training, about. Then a site search for: beginner, new member, first class, intro, introductory, orientation, trial, foundations, on-ramp, fundamentals, getting started, all levels.
Step C, evidence. Only pages on the business's own domain (or its brand's official domain) count. Third-party listings (Yelp, MapQuest, poyst, atly, ClassPass, etc.) never count, including their "generated from the website" summaries. Reviews never count. Blog articles with general advice are not a service. Save URL, exact quote and date for every code. Time cap: 10 minutes per gym.
Tool: the Chrome browser (WebFetch needs a separate approval for every site the AI links to, which does not scale).

#### Codebook (each gym gets every flag that applies, plus one main level)
Explicit beginner support, from strongest to weakest:
- E1 Beginner program: a named class, course or track explicitly for beginners or new members (e.g. "Beginner Strength", "Foundations", "On-Ramp", "Intro to Lifting").
- E2 Introductory class or first session with instruction: a free or paid first class, intro session or trial class led by staff.
- E3 Onboarding support: equipment orientation, new-member consultation or assessment, free first personal training session, starter plan from a coach, for new members.
Not explicit:
- G Generic welcome only: "all fitness levels welcome", "judgment-free", "for everyone", "just getting started in their fitness journey" (pilot: Gym 244), "beginner-friendly" used as an adjective with no service named.
- N No published evidence found after the full check.
Other flags (recorded, not counted as beginner support in the main measure):
- T Trial access only: a free pass or free week to use the facility, with no instruction (pilot: Chuze 7-day trial).
- PT Personal training offered to everyone. Personal training alone is not beginner support unless it is offered specifically to beginners or new members.
- C Counter-evidence: the gym's own pages say it is for experienced or competitive athletes only, or require prior experience. "No evidence" is never coded as counter-evidence.
- U Unverifiable: no official site or location page found, closed, or the business cannot be identified. Excluded from rate denominators and reported separately.
Chain rules: a brand-wide offer counts for a location only if the brand says it applies at all locations or the location page shows it. "At select locations" needs the location page. A brand offer that cannot be confirmed for the location is flagged and tested both ways.
Main level = highest of E1 > E2 > E3 > G > N.

#### Business type and ownership
- Chain: the brand lists 10 or more US locations on its own locator (franchises count).
- Small multi-site: 2 to 9 locations. Independent: 1 location.
- YMCA and other nonprofit community centers: own group.
- Format: full-access gym, class-based studio, personal-training or small-group studio, CrossFit affiliate, community center. (Pilot: the personalized prompt pulled toward personal-training studios.)

### 7. Measures and analysis
Primary: share of recommendations with explicit beginner support (E1, E2 or E3), personalized vs standard, for each assistant. Wilson 95% intervals; difference with a bootstrap over cities (city is the cluster).
Repeat-variability baseline: average overlap (Jaccard) between repetitions of the same prompt vs overlap between the standard and personalized lists for the same city and assistant, with a permutation test. If the cross-condition overlap is not lower than the repeat overlap, we say the change is within normal variation.
Evidence ladder: distribution of E1/E2/E3/G/N/C by condition.
Claim check: for each beginner claim the AI made, Supported by the gym's own pages / Not found / Contradicted, and the stated basis (own info, reviews, none).
Chains vs independents: chain share by condition; explicit support rate by ownership type within each condition.
Sensitivity: (a) strict = E1 or E2 only; (b) brand-level offers counted vs not; (c) unique gyms instead of mentions.
Reporting rules: no causal claims; groups under 30 are examples only; we do not declare an overall "winner" assistant if the answer changes with the sensitivity rules. Two-sided tests, alpha 0.05, McNemar where answers are paired.

### 8. Human review (as in Christmas)
the research team member reviews a random sample of 20 coded gyms plus every C (counter-evidence) and every disagreement. AI-assisted coding is never recorded as human review.

### 9. Shareable visual (based on real results only)
- "The evidence ladder": two stacked bars per assistant (standard vs personalized), from E1 down to N.
- One ranking: the four groups (ChatGPT standard, ChatGPT personalized, Claude standard, Claude personalized, about 90 recommendations each) ranked by share with explicit beginner support.
- If the claim check is strong: a waffle of "AI said it's beginner-friendly" claims by what the gym's own site shows.

### 10. Pilot (Tucson AZ, Dec 25, 2026, 4 answers, excluded)
| | Standard | Personalized |
|---|---|---|
| ChatGPT | Tucson Strength, Chuze Fitness (chain), LA Fitness (chain) | Diaz Fit, Gym Two Forty Four, Telos Strength & Conditioning |
| Claude | Tucson Strength, Frontline 24/7 Fitness, Gym Two Forty Four | The Protocol Strength & Conditioning, Prestige Fitness, Lohse Family YMCA |
What the pilot changed in the protocol:
1. Both chains disappeared in the personalized answers, replaced by personal-training and small-group studios. So business format and "PT is not automatically beginner support" were added.
2. Claude based every beginner claim on Google reviews; ChatGPT made unsourced claims ("Specifically caters to beginners"). So the claim-basis field was added.
3. ChatGPT's "Visit Diaz Fit" link went to an unrelated business. So the identity check was added.
4. Third-party pages carry AI-written summaries "generated from the website". So only official domains count.
5. One ChatGPT answer ended with a connection error after the list; one Claude answer added a backup gym; ChatGPT showed an ad. So rules 1, 3 and 4 in section 5 were added.
6. Gym Two Forty Four was the only gym in both conditions; its site has only a generic line, coded G.

### 11. Limits we will state
Published evidence is not the same as the real experience; a gym can be welcoming without saying so online, and a "beginner class" may not feel beginner-friendly. We measure what a consumer (or an AI) could verify before walking in. One week in late December, two assistants, ten large cities, collected from outside the US.

### 12. Timeline (tight for Dec 30)
- Dec 28: your approval, protocol lock, collection (about 4 hours).
- Dec 28 to 29: verification of the unique gyms (estimate 120 to 200), Checkpoint 2 (ranked findings) and your 20-gym review.
- Dec 29: charts and page draft (Checkpoint 3).
- Dec 30: publication approval (Checkpoint 4) and publish.

---------------------------------------------------------------------------
## PART B. Approved changes and pre-registered analysis plan (added Dec 28, 2026, before main collection)

Approval: the research team member approved the methodology on Dec 28, 2026 (07:22 Asia/Bangkok): 10 US cities, 120 answers, 3 repetitions per condition, the codebook. Publication target Dec 30 (US time), fallback Dec 31. the research team member reviews 20 coded gyms at Checkpoint 2.

### B1. Changes requested by the research team member
1. Secondary research question (now formal): how national chains, independent gyms and boutique fitness studios are distributed in standard vs personalized answers, and whether personalized searches open visibility for smaller local businesses.
2. Personalization effect must be separated from natural repeat variability (B4).
3. AI claims and website verification are reported separately (B6). Missing published evidence never means the gym lacks beginner services; wording on the page will say "did not publish" or "we could not find on its website".
4. A free trial or introductory session counts as beginner support ONLY if the gym's page explicitly says it includes guidance, orientation or instruction. Otherwise it is T (trial access).
5. Literature and seasonality figures are re-verified by opening the source before publication (GymMaster 10.6%, Second Measure 79%, Uberall, BrightLocal, Temso, Trends).

### B2. Units, denominators and repeated businesses
- Answer: one chat response (120 planned).
- Recommendation slot: one of the (up to) three main gyms in an answer. This is the primary unit, because it is what a consumer sees. A gym named in 3 answers counts 3 times.
- Unique gym: one physical location (name + address). Each unique gym is verified once; its code is joined to every slot that names it.
- Denominator for rates: all slots in the group whose gym is verifiable (not U). U slots are reported separately. Sensitivity: U counted as N.
- If an answer names fewer than 3 gyms, the missing slots do not exist (no imputation). Non-gym answers (e.g. an app, a park) are coded "not a gym" and excluded from rates, reported.

### B3. Primary outcome and test (decided before collection)
Primary outcome: share of recommendation slots whose gym publishes explicit beginner support (E1, E2 or E3), personalized vs standard, pooled over both assistants. Also reported per assistant.
- Point estimates with Wilson 95% intervals.
- Difference (personalized minus standard) with a 95% cluster bootstrap interval, resampling the 10 cities (10,000 draws).
- p-value: paired permutation test, swapping condition labels within each city x assistant x repetition pair (10,000 permutations). Alpha 0.05, two-sided.
Secondary outcomes: strict share (E1 or E2); share with generic-only (G); share with no evidence (N); unique-gym level versions of all of these.

### B4. Personalization vs natural variability
- For each city x assistant, compute Jaccard overlap (by unique gym) for: within-condition pairs (3 standard pairs + 3 personalized pairs) and cross-condition pairs (9).
- Personalization changes the list beyond normal variation if mean cross-condition overlap is lower than mean within-condition overlap. Test: permutation of the 6 condition labels within each city x assistant (10,000), one-sided as pre-registered direction (cross < within), also reporting the two-sided p.
- Also reported: "stable picks" = gyms in at least 2 of 3 repetitions of one condition and in none of the other condition.
- The beginner-support difference (B3) is interpreted only together with this: if lists do not differ beyond noise, no effect of personalization is claimed.

### B5. Secondary question: chains, independents, boutique studios
Ownership: national/regional chain (10+ US locations on the brand's own locator, franchises included); small multi-site (2 to 9); independent (1); nonprofit community (YMCA, JCC, rec center).
Format: full-access gym; boutique studio (class-based: e.g. Orangetheory, F45, barre, cycling, boxing, Pilates); personal-training / small-group studio; CrossFit affiliate; community center.
"Boutique fitness studio" for the headline split = class-based boutique + personal-training/small-group studio.
Measures: share of slots by group, standard vs personalized (pooled and per assistant); explicit support rate by group within each condition. Groups under 30 slots are described as examples only.

### B6. Claims vs verification
- Claim: any sentence in an answer that attributes a beginner-related feature to a named gym.
- Claim type: service claim (classes, orientation, coaching, trial, programs) or atmosphere claim (welcoming, friendly, not intimidating, all levels).
- Stated basis: gym's own information / reviews / other source named / none.
- Verification (service claims only): Supported on official site / Not found on official site / Contradicted. Atmosphere claims are recorded as "not verifiable from published services" and are never called false.

### B7. Coding procedure
- Primary coding is AI-assisted (Claude), blind to condition and assistant, from the gym's own pages, with URL + quote saved for every code.
- Human review: the research team member reviews a random sample of 20 coded gyms (seeded random draw, seed 20261228) plus all C codes and unclear cases. Results are recorded as human review only for the items she actually reviews.

### B8. Reporting
No causal claims; no overall "winner" assistant if the ranking changes under the sensitivity rules; groups under 30 are examples. Headline "Can AI Find a Gym for People Who Hate Gyms?" is used if the results answer it directly (yes, partly or no).
Local AI Registry takeaway (not a finding): businesses need to publish not only what they offer but who they serve, so AI has reliable information for personalized searches.

## Changes after the plan was locked

The plan (protocol_v2_locked.md) was locked 2026-12-28T00:22:48Z, before the first main-collection question.

1. (2026-12-28 ~00:28 UTC, during collection) Collection procedure fix, not a rule change. Claude incognito did not start a new chat when the same tab was sent to claude.ai/new?incognito. Two answers sent in that same chat were excluded and rerun in new chats (see the exclusions log). From then on every Claude answer ran in a new browser tab.
2. (2026-12-28, during verification, before analysis) Matching corrections:
   - SEA-frog was the same location as SEA-fotg-ballard (Fitness on the Go, Ballard) and was merged into it.
   - DEN-egym was renamed DEN-egym-unionstation (label only; the location did not change).
3. (2026-12-28, during verification) Official-site corrections, following the rule that only the gym's own domain counts:
   - TruFit: the domain the AI linked (clubtrufit.com) is parked; the brand's site trufitathleticclubs.com was used.
   - Control Lab (Philadelphia): coded from controlabphilly.com.
   - NAS-getfit615: no official site found; the AI linked a different business's site (360fitcoach.com), which was not used as evidence. Coded U.
4. (2026-12-28, during verification) Blinding. The plan said coding would be blind to question and assistant. The coding worked from each gym's name, city and website, not from the answers, but the same AI (Claude) had collected the answers, so it was not fully blind. The page says this.
5. (2026-12-28, after preliminary results, requested by the research team at Checkpoint 2) Added checks for repeat picks of the same gym, reported next to the pre-registered tests and labeled as added: bootstrap over gyms; bootstrap over cities and then gyms within them; each gym counted once per question with a Fisher exact test; logistic regression (GEE, independence working correlation, gym-clustered errors, fixed effects for city, assistant and repetition); logistic regression with city-clustered errors; leave-one-city-out. A first GEE with exchangeable correlation was not used because every pick of a gym shares one code, which made that model degenerate.
6. (same request) Problem cases reported in three separate groups: website evidence unavailable, closure announced by the business, and website contradicts an AI claim.
7. (same request) Free consultations and assessments (E3) reported separately from structured support (E1 or E2) in every main chart. This was already a pre-registered secondary outcome.
8. (after preliminary results) Exploratory analysis added: comparison of welcoming or beginner-friendly language in answers with each gym's published support level (keyword search, checked by reading samples).
9. (2026-12-28, page writing) Second Measure (79% January figure for Planet Fitness, 2017 data) is not cited on the page: when rechecked, the address now redirects to a Bloomberg product page, so the figure could not be opened again.
10. (2026-12-28, after preliminary results, at the research team's request) Ownership reporting: single-location independent businesses are reported on their own, with nonprofit community centers (one pick per question) counted separately, and the same robustness checks as the main outcome. The ownership split itself was pre-registered (B5); the added checks were not.
11. (2026-12-28, page writing) The 9 gyms left out of the support rates are reported as two groups everywhere: 8 with no readable official website (16 picks) and 1 whose own website announced its closure (3 picks).
12. (2026-12-29/30) Human review replaced by an AI-assisted secondary review. The planned independent human check of 37 gyms (20 random, 17 uncertain) was not completed. The research team member reviewed the draft results, decided some cases directly (FFC Gold Coast and illuminate Heights stay E3; The Venus Club stays E3 with its updated evidence; E.F.F.E.C.T. and Snap Fitness Glenwood Park stay G; Friends of the Gym keeps its code and corrected link) and set written rules for the rest:
   - R1: complimentary personal training or a free first session is E3 unless the evidence explicitly describes instruction during that introductory session (then E2);
   - R2: general coaching, form guidance or modifications for all levels do not establish a dedicated introductory session (a free trial with only that is G);
   - R3: a named class explicitly for beginners or first-timers is E1 (the codebook's E1 definition);
   - R4: a free trial without guidance is G, not N;
   - R5: a pick whose location cannot be identified is not a verified location (codebook U: "the business cannot be identified");
   - R6: where evidence stays ambiguous, the most conservative supported code is used.
   Claude applied the rules to the 37 gyms and to every other gym with the same evidence pattern: 41 gyms reviewed, 29 codes changed: 13 E2 to E3; 5 E3 to G; 2 E2 to G; 1 E1 to G; 2 E2 to E1; 1 G to E1; 1 E3 to E2; 1 N to G; 3 to U (2 from E2, 1 from G). The codebook itself was not changed. Every change and reason is in analysis/secondary_review_log.csv and in the picks file. Some pages were rechecked on 2026-12-29 (Fitness Works, Memorial Athletic Club, Han Training, EoS Fitness, Iron Sight, The Venus Club, E.F.F.E.C.T., Snap Fitness). The pre-registered "uncertain cases" sensitivity checks still test the formerly uncertain gyms both ways. This is not independent human validation, and no code is reported as human-validated.
13. (2026-12-29/30) Effect of item 12 on results, reported as found: the primary outcome went from 67.9% vs 82.1% (draft) to 66.9% vs 76.7%. Its pre-registered 95% interval from resampling cities now includes zero (-2.6 to +21.4 points) while the pre-registered permutation test gives p = 0.027, so the page reports it as not confirmed. The boutique and ownership results do not depend on the codes and did not change.
14. (2026-12-30) One AI claim ("Ask about an introductory session", NAS-alloy-capitolview) is verified against the website's free Starting Point Session, independent of whether the session is coded E2 or E3.

## Exclusions and reruns log (main collection)

1. 2026-12-28 ~00:28 UTC. Claude incognito: navigating the same tab to claude.ai/new?incognito did NOT start a new chat. Answers 01-PHO-S1-CL, 01-PHO-P1-CL and the first 01-PHO-P2-CL attempt were sent in ONE conversation (confirmed by scrolling: S1 prompt at the top). The P2 reply said "My picks are the same as in my last message".
   - 01-PHO-S1-CL is kept: it was the first message of that chat, so it is a clean answer.
   - 01-PHO-P1-CL is EXCLUDED (it followed S1 in the same chat). Text saved as protocol/excluded_01-PHO-P1-CL_same-chat.txt. Rerun in a fresh chat.
   - 01-PHO-P2-CL first attempt is EXCLUDED (third message of the same chat; not saved beyond this note). Rerun in a fresh chat.
   - Fix from here on: every Claude answer runs in a brand-new browser tab that is closed afterwards. ChatGPT logged-out runs were checked: each page showed only its own prompt and a new chat URL.
   - Same issue may have affected pilot P4 (Tucson), which is excluded from results anyway.
