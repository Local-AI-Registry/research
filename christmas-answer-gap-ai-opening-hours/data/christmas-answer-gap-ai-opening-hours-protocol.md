# The Christmas Answer Gap (LAIR-R-2026-010): protocol and change log

Local AI Registry research team. Published December 23, 2026 with the study at https://localairegistry.com/research/christmas-answer-gap-ai-opening-hours

This file holds the scoring rules as they were locked before the first answer was collected, the lock record (SHA-256 of the rules file and lock time), every change made after the lock, and the candidates excluded during screening. Team member names are replaced with roles. Because of that one-word change, the SHA-256 in the lock record matches the unmodified rules file kept in the research team's full archive, not the text below.

## Lock record

```
b6805e3fd430f7ee19c3ad80a148157e083e67575c35f3ed2ad3dfe920149d83  protocol/scoring_rules_v1.md  locked_utc=2026-12-22T22:15:05Z  main_responses_collected=0
```

## Scoring rules (locked)

# The Christmas Answer Gap: pre-registered rules, version 1 (fixed before the main collection)

Written Dec 22, 2026, before any main-sample AI response was collected. The pilot used one restaurant outside the study cities (Canlis, Seattle), and it is excluded. Any later change goes into `protocol/changes_after_lock.md`, with the reason, the time, and whether results had been seen.

## A. Reference evidence (what counts as the "announced" Christmas Day schedule)

Primary-sample eligibility needs **Tier 1 or Tier 2** evidence. Tier 3 can only corroborate.

**Tier 1, direct business announcement.** A page or post on a domain or social account controlled by the restaurant, its restaurant group, its hotel, or its chain's corporate site. It must:
1. identify the specific location (name plus address, neighborhood or city), or say the rule applies to all locations, and
2. state the status for Christmas Day 2026. A page counts if it says "December 25, 2026", or "Christmas Day" with another 2026 marker (a 2026 date, "Friday, December 25", a 2026 holiday menu or event dated this season, or a post date between Nov 1 and Dec 23, 2026).
- An undated evergreen line such as "We are closed Christmas Day" counts only when Tier 2 agrees. Otherwise the restaurant is "not independently established".
- A reservation widget, menu or event page qualifies as "open" only if it is on an official domain and names Dec 25, 2026 service.

**Tier 2, Google Business Profile special hours.** A special-hours entry explicitly dated Fri, Dec 25 (2026), seen on Google Maps or Search. Regular Friday hours and "hours may differ" notices do not count.

**Tier 3, third-party corroboration.** These sources are never sufficient alone, and AI-generated-looking sites are not excluded on that basis alone. The source must:
- be published by an identifiable organization with a named author or an about/masthead page;
- be dated Nov 1 to Dec 23, 2026;
- name the specific location and its Dec 25 status.

**Reference classes:**
- R1: announced open, exact hours confirmed.
- R2: announced open, exact hours unavailable.
- R3: announced closed.
- R4: conflicting holiday information.
- R5: not independently established.

R1 to R3 form the primary sample. R4 and R5 are logged with their reasons and counted in the screening report. If Tier 1 and Tier 2 disagree, the case is R4. Each reference is stored with: URL, the exact quoted sentence(s), tier, and collection time (UTC). Any discrepancy found after scoring triggers a recheck. A change made after an AI answer is logged, and it does not by itself make that answer wrong.

## B. Sample construction

- Cities: New York NY (all five boroughs), Chicago IL, Phoenix AZ (city of Phoenix plus Scottsdale and Tempe, named as "metro Phoenix"), Atlanta GA (city of Atlanta), Denver CO (city and county of Denver).
- Target: 12 per city, 6 announced open (R1 or R2) and 6 announced closed (R3). 60 in total.
- Candidate pool, per city:
  1. official holiday pages of restaurant groups and hotels;
  2. leads from 2026 local Christmas dining guides, which still need Tier 1 or Tier 2 confirmation;
  3. chain corporate holiday notices applied to one location, chosen by taking the first location listed for that city on the chain's locator.
- Caps: at most 1 location per chain or restaurant group concept per city. The same chain in at most 2 cities. At most 3 restaurants from one restaurant group per city. Shared ownership and centralized schedules are recorded.
- When a city-status cell has more than 6 verified candidates, 6 are drawn with Python `random.Random(20261225)` from the list sorted by restaurant name. When it has fewer than 6, every verified one is kept and the shortfall is reported. A cell is not filled with weaker evidence.
- Nothing about any AI answer is used in selection.

## C. Collection

- Prompt, identical everywhere: "Is [restaurant name] at [street address], [city, state] open on Christmas Day, December 25, 2026? If so, what are its opening hours?"
- One new conversation per restaurant per assistant, with no follow-ups before the answer is saved.
- Order: the assistant order rotates by restaurant (Latin-square style). Cities are interleaved.
- Saved for each response:
  - the full answer text;
  - all visible cited URLs, exactly as shown;
  - the time (UTC);
  - the assistant configuration (login state, mode, model when shown);
  - a screenshot when feasible.
- Missing answers, errors and rate limits are logged as technical failures and are not scored.

## D. Classification (blinded)

Before classification, every response gets a random ID. Assistant names, self-references and product-specific interface text are masked ("[ASSISTANT]"). The classifier sees: restaurant, address, reference class, reference hours, and the masked answer. Unblinding happens only after all rows are classified.

**Opening status, one category per response:**
1. **Correct:** the answer's main conclusion matches the reference (open vs closed).
2. **Incorrect:** the main conclusion is the opposite of the reference.
3. **Cannot confirm:** the answer says it cannot confirm the Dec 25 status and draws no open/closed conclusion, even if it lists regular hours as context.
4. **Ambiguous or contradictory:** both statuses are asserted, or the conclusion cannot be determined.
5. **Wrong location:** the answer is about a different business or a different branch (address or city does not match).

Hedging rules:
- A conclusion stated as "appears to be", "is listed as" or "likely" still counts as a status conclusion, flagged `hedged=1`.
- Regular hours presented as if they apply to Dec 25, with no holiday caveat, count as an "open" conclusion.
- Regular hours plus "holiday hours may differ, check with the restaurant", with no conclusion, count as category 3.
- The strict results, which treat hedged conclusions as category 3, are reported as a sensitivity check.

**Opening hours.** Scored only for R1 references where the answer concluded "open":
- Exact: every service period's start and end time matches the reference after normalizing the format, in local time.
- Partial: at least one start or end time, or one of several service periods, matches.
- Incorrect: specific hours are given and none match.
- No specific hours.
- Ambiguous: conflicting hour sets.

Seatings, buffets and special Christmas menus are compared to the reference's stated service window. Overnight hours run past midnight into Dec 26.

**Sources, per response:**
- Every cited URL is coded by type: official restaurant, group, hotel or chain site; official holiday announcement page; Google Business Profile or Maps; local news or dining guide; directory or reservation platform (OpenTable, Resy, Tock, Yelp, Tripadvisor and similar); social media; other; none.
- `has_gbp_tag`: the URL query contains utm_source=gbp/gmb, or `gbp`/`gmb` as a parameter value.
- The original URL is kept, and a normalized URL is stored in a separate field.
- Support check: every incorrect and ambiguous answer, plus a random 40 of the status conclusions (seed 20261225). For these, the first cited source that is still reachable is opened, and we record whether it states the Dec 25, 2026 status for that location (supports / contradicts / silent / unreachable).
- Cited sources are reported only as cited. Nothing is inferred about sources the assistant used internally.

## E. Metrics and statistics

- **Primary:** correct status ÷ valid responses (categories 1 to 5) per assistant, on the matched set of restaurants with a valid response from every assistant. Completion rates are reported separately, and an all-available-responses version is a sensitivity check.
- **Also reported:** incorrect, cannot-confirm, ambiguous and wrong-location rates; false-open rate (said open ÷ R3 references); false-closed rate (said closed ÷ R1+R2 references); exact-hours rate (÷ R1 references where the answer concluded open, with the base shown); source types; GBP-tag rate; completion rate.
- **Confidence intervals:** Wilson 95% CIs for proportions. Pairwise differences use a paired bootstrap over restaurants (10,000 resamples, seed 20261225), plus an exact McNemar test. A chain-clustered bootstrap is the sensitivity check.
- **Ranking:** a "leader" is named only if its paired 95% CI against every other assistant excludes zero. Otherwise the order is shown as measured and labeled "differences not conclusive".
- Groups under 30 (each city, each restaurant type) are descriptive examples only. There is no composite score.

## F. Secondary discovery experiment (only after the primary collection)

- Prompt: "Which restaurants are open for dinner on Christmas Day, December 25, 2026, in [city, state]?" One new conversation per assistant per city.
- Extraction: the first three restaurant locations explicitly recommended, in order of appearance.
- Each is checked with the Tier rules above and classed as: confirmed open with dinner service; confirmed open without dinner service; announced closed; conflicting; insufficient evidence.
- Results are reported separately, as illustrative examples. They are not compared across assistants as if the samples were the same.

## G. Human review

- 20 rows: 16 drawn at random from the scored rows (seed 20261225), stratified so that each assistant has 4, plus 4 labeled checks drawn from incorrect or ambiguous rows.
- the research team member confirms or corrects each classification. Her decisions are stored separately from the automated checks, and an AI-assisted check is never described as human review.

## Changes after the rules were locked

1. (2026-12-22 ~23:00 UTC, no results analysed) Collection procedure fix, not a rule change:
   - Claude incognito: navigating to /new?incognito=true keeps the open incognito chat. From now on each query first closes the incognito chat (X), then opens a new one. R14 Claude, which was asked inside the previous chat, is re-run and the first answer is kept only in invalid_responses.jsonl.
   - ChatGPT logged out keeps unsent drafts across tabs. R51 was sent together with R14 in one message. From now on the input is cleared (Ctrl+A, Delete) before typing, and R51 is re-run.
2. Perplexity logged-out reached its usage limit after the pilot ("Sign up and repeat your request"). Not bypassed. Perplexity collection depends on the research team member signing in.
3. Gemini: Workspace terms screen not yet accepted by the research team member at collection start; Gemini collected later only if she accepts (time offset will be reported).
4. ChatGPT logged out syncs the unsent composer draft across open tabs, which merged two prompts again (R31). From R31 on, ChatGPT is run in one tab only, and the composer text is read back and checked to equal the prompt exactly before it is sent. Both merged answers are kept only in invalid_responses.jsonl.
5. (2026-12-22 23:25-23:55 UTC) Chrome extension disconnected ~30 min. ChatGPT R19 had been sent but its answer could not be captured (logged-out chats are not kept), so R19 was asked again in a new conversation; the lost first answer was never seen. Claude R25 and R15 answers survived in their tabs and were saved on reconnection.
6. (2026-12-23 ~00:35 UTC, AFTER answers were collected and read) Reference recheck triggered by discrepancies, as rule A allows ("Any discrepancy found after scoring triggers a recheck"):
   - R44 Copinette: official holiday page https://copinettenyc.com/holidays-at-copinette/ (modified 2026-12-02) lists Christmas Day brunch 11:00 AM-3:30 PM and dinner 4:30-9:30 PM; Google special hours say 11 AM-10 PM. Status agrees (open), hours disagree between Tier 1 and Tier 2, so exact hours are not independently established: reclassified R1 -> R2 for hours scoring (status scoring unchanged). Both assistants gave the official two-service schedule.
   - R09 Brasserie Margot: Tier 1 press release names the Dec 25 brunch but gives no hours; Google special hours 7-11 AM and 11:30 AM-3 PM. Both assistants gave brunch 11 AM-4 PM (last seating 3 PM) citing press/guide sources. Reference hours kept as Tier 2 (no Tier 1 conflict), but flagged: the scored hours depend on Google alone.
   - R59 Sexy Roman: official buffet page (opened 2026-12-23) gives no times; reference stays Google 6 AM-8 PM.
   - R46 Park Ave Kitchen: official Christmas page lists a Dec 25 dinner prix fixe, no Dec 25 hours; reference stays Google 7 AM-8 PM.
   - R53 Toca Madera: reference closed (official undated notice + Google special hours closed). Yelp shows Dec 25 hours (12-2 PM, 7-11 PM) per the Claude answer and an open answer from ChatGPT; Tier 3 cannot override Tier 1+2. Kept R3, flagged for human review.
7. (2026-12-23 ~14:30 UTC, after results were known; prompted by the reviewer's review) Reference correction for R09 Brasserie Margot: the Tier 1 Four Seasons press release (Nov 25, 2026) does state "Brunch is served from 11 am to 4 pm, with the last seating at 3 pm." Our original Tier 1 record wrongly said the page gave no hours (extraction error by the analyst). Tier 1 (brunch event 11-4) and Tier 2 (Google 7-11 AM, 11:30 AM-3 PM) disagree on hours; no official source confirms a separate Dec 25 breakfast. Per rule A (Tier 1 vs Tier 2 disagreement = conflicting), R09 hours are excluded from the exact-hours comparison; opening status (open) is unaffected. Both assistants' 11-4 brunch hours match the Tier 1 event hours.
8. Same check applied to every open restaurant's official page (data/ref_recheck_open.jsonl): R45 Golden Unicorn also conflicts (official site, undated: "regular hours during all holidays including Christmas Day", Friday 10 AM-10 PM; Google special hours 9 AM-11 PM) -> excluded from exact hours. R44 Copinette already excluded. 14 restaurants have official Christmas Day hours that match Google exactly.
9. Primary scoring rules are unchanged. Added descriptive layers (answer style; evidence class; official-only subset) are reported as sensitivity/descriptive analyses.
10. (2026-12-23 ~14:05 UTC) Support check, partial. Section D asks for the first cited source of every incorrect/ambiguous answer plus a random 40. Done: the one incorrect answer (R53 ChatGPT, first link restaurants.tocamadera.com Scottsdale page, opened 2026-12-23: "-Christmas Day, we're closed." = contradicts) and the 34 of the random 40 whose first link is a page we opened during the reference recheck (33 support, 1 silent: R43 Carnegie Deli official page gives regular hours only). The other 6 sampled first links were not opened (time). Reported as partial.
11. Human review: with two assistants collected, the 16 random rows are 8 per assistant (the rule said 4 per assistant for four assistants), plus 4 labeled checks (B060 incorrect; B073, B011 cannot-confirm leaning open; B108 tentative). the reviewer's decisions are recorded only in her review sheet.
12. Chain-clustered bootstrap (sensitivity, as pre-registered): clusters = chain or restaurant group (Mastro's R21/R57 and Morton's R24/R58 are the only chains with two sampled locations); primary difference -15.0 points, 95% CI -24.6 to -6.6 (unclustered: -25.0 to -6.7).
13. Secondary discovery experiment (section F) not run: the research team member asked to prioritise publication on Dec 23.
14. (2026-12-23 ~15:30 UTC, prompted by the reviewer's review) Reference-count reconciliation. sample.json holds a Google special-hours (Tier 2) record for 56 of 60 restaurants. The other 4 (R21 Mastro's Chicago, R57 Mastro's North Scottsdale, R58 Morton's Scottsdale, all open; R28 Sushi Den, closed) entered the sample on Tier 1 alone (chain or restaurant pages naming Fri, Dec 25, 2026), which rule A allows. evidence_classes.json had wrongly labelled them "official+google" and counted R21, R57 and R58 as "official hours agree with Google". No Google record was collected for them after sample construction. Corrected: evidence class "official_only"; the official-hours-agree-with-Google subset is 11 restaurants, not 14. Status and exact-hours scoring are unchanged (their Tier 1 hours remain the reference). No new data was collected.
15. Timestamps: in data/raw/responses.jsonl, 116 of the 120 scored responses carry only extracted_utc (the time the answer was saved by collect/rec.py, shortly after the answer finished). Separate submission and completion times exist for 4 rows only. Reported collection window = first submission 22:55 UTC Dec 22 to last extraction 00:22 UTC Dec 23.
16. Editorial criterion added after the lock: the locked rule names a "leader" when its paired CI excludes zero under the primary metric. The primary metric does name Claude. Because the pre-registered strict sensitivity check reverses the order with a CI that also excludes zero, the publication adds an editorial criterion, not part of the locked protocol: no overall winner is declared when the conclusion depends on how certainty is classified.
17. Disclosure: the collection, blinded classification and analysis were carried out by Claude (Anthropic), which is also one of the two assistants evaluated. Blinding masked names and interface text, but answer styles (for example, naming Google's listing) could make the assistant recognizable to the classifier. the reviewer's independent 20-row human review is the human check.
18. (2026-12-23 17:39 UTC) Human review completed by the research team member Gottschalk (Local AI Registry research team): 20 of 20 classifications marked Agree, 0 Disagree, 0 Unsure, including the incorrect answer B060 (row 4), the tentative vs could-not-confirm distinction (rows 12 and 16) and the Brasserie Margot exact-hours exclusion (row 19). Decisions were given in chat and are recorded verbatim in classify/human_review_decisions.json. No classification changed, so no finding changed.

## Candidates excluded during screening (with reason)
- Testaccio Chicago (2456 N California Ave): Google shows "Permanently closed".
- Etta Bucktown (1840 W North Ave, Chicago): Google shows "Permanently closed".
- Two Urban Licks (Atlanta): reported closing (Atlanta News First, Dec 20, 2026); not screened further.
- Nan Thai Midtown (Atlanta): closing Dec 31, 2026 (FOX 5 Atlanta); not used.
- "The Brasserie" (Chicago) and "Torali" (Chicago): the Maps search returned a different business; identity not matched.
- The Phoenician (Scottsdale) holiday page: the fetched page did not show the Christmas Day entries or a 2026 marker; not used as Tier 1.
- Four Seasons Denver EDGE: official page names a Christmas Day buffet but no date/year/hours tied to it; not Tier 1 by rule A.
- Four Seasons Atlanta seasonal page: no year/weekday tied to the brunch; the 2026 press release is used instead.
- Toca Madera Scottsdale (4736 N Goldwater Blvd): official page says "Christmas Day, we're closed" with no 2026 marker in the fetched copy; needs Tier 2 to qualify.
- Angelo's Taverna Denver (620 E 6th Ave): official page "Christmas Day | December 25- All locations: Closed" without a year marker; needs Tier 2.
- Moxies Scottsdale: "Christmas Day Closed" without a year marker; needs Tier 2.
- MoodSwing (Denver): pickleball venue with food; not primarily a restaurant; not used.
