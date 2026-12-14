---
title: "Same Business, Many Addresses: When one business has several listings, how does a search system know which location is the right one?"
author: Local AI Registry Research Team
publisher: Local AI Registry (https://localairegistry.com)
date: 2026-12-14
canonical: https://localairegistry.com/research/same-business-many-addresses
license: CC BY 4.0
---

[Local AI Registry](https://localairegistry.com) › [Research](https://localairegistry.com/research) › Same Business, Many Addresses

Local AI Registry research · Published December 14, 2026

# Same Business, Many Addresses

*When one business has several listings, how does a search system know which location is the right one?*

By the [Local AI Registry Research Team](https://localairegistry.com/research/same-business-many-addresses#authors)

A business moves across town. A chain opens a second branch a mile from its first. A directory keeps the old address after the new one appears somewhere else. A person can usually sort this out. A search system has to work it out from records, such as names, addresses, phone numbers and map pins, and those records do not always agree. So when several records share one business name, how does the system know which location someone means?

This is not only a thought experiment. During this study we found a restaurant in Hudson, New Hampshire that moved in February 2026 but was still listed at its old address in the November 2026 release of Overture Maps, an open dataset of places used to build maps and search tools. That is one documented case, [described later](https://localairegistry.com/research/same-business-many-addresses#real-cases), and it was not part of the main search test. To study the question more broadly, Local AI Registry combined three kinds of evidence from the Manchester-Nashua, New Hampshire area: real listing records, AI-assisted checks of public web sources, and a controlled test with an open-source search system. We did not observe real customers, and we did not test ChatGPT, Gemini or Google.

The short answer

A local business's identity is spread across many online records, and those records do not always agree. Local AI Registry tested whether a search system can still find the right branch of a chain when one detail, the street address, is missing from its listing. In a controlled test of 95 branches of 41 chains in the Manchester-Nashua, NH area, an open-source search system ranked the right branch first in 99.0% of searches with the street address in the listing and in 47.4% without it. The searches used the exact address from the listing, a favorable case, so the result shows how much one field mattered in that system; it does not show how ChatGPT, Gemini or Google behave.

- **99.0% vs 47.4%** Right branch ranked first, with and without the street address in its listing (95 branches, open-source search)
- **106 of 2,192** Local business listings (4.8%) with a potential identity conflict signal, Overture Maps data
- **28 of 95** Chain branches that shared their town with another branch of the same brand

## What this study asks

The study answers three related questions. Each one uses a different kind of evidence and a different set of records, so they do not measure the same thing.

1. **What happens when a branch's street address is missing?** A controlled test with an open-source search system. We searched for 95 branches of 41 chains among all 17,845 Overture Maps place records in the area, changing one field at a time.
2. **What do real listing records look like?** A check of all 2,192 listings in six local business categories for potential identity conflict signals, such as duplicates or map pins far from their address, plus AI-assisted checks of selected cases against public web sources. A signal means a record needs a check, not that it is wrong.
3. **What happens when two records compete?** The same search system, with a simulated copy of each branch's listing at a different address. The copy is a test device, not a real outdated record.

In short: 17,845 is everything the search system could return, 2,192 is the set of listings we audited for conflicts, and 95 is the set of branches we searched for.

## Key findings

1. **A missing street address made the right branch much harder to find.** In a controlled open-source search test of 95 chain branches in the Manchester-Nashua, NH area, the right branch came first in 99.0% of searches with the street address in its listing and in 47.4% without it (51.6 percentage points). The search used the exact address, a favorable case; ChatGPT, Gemini and Google were not tested.
2. **For chains, brand plus town is often not enough.** For 28 of the 95 branches, another branch of the same brand was in the same town. The drop appeared in all four search setups tested, including one that also weighs distance (99.0% to 62.1%).
3. **Potential identity conflicts are common enough to check for.** 106 of 2,192 local business listings (4.8%) in the area's Overture Maps data carried a potential identity conflict signal, including 16 same-address pairs with map pins 0.5 to 7.2 km apart. These are flags for a check, not confirmed errors and not an error rate.
4. **A second listing at another address can compete with the real one.** With a simulated copy of each listing at a different address, brand + town searches could not reliably tell the copy from the real listing: the copy's first-place score was 51.1%, with ties shared, and it came first on its own in 27.5% of searches. Ties and small differences in address length decided the order. Searches with the full street address never ranked the copy first.
5. **Real listings can keep an old address.** An AI-assisted web check of 20 randomly drawn test branches confirmed 16 at their listed address, found 1 documented move still listed at the old address, and left 3 unresolved. No person validated these checks.

## Can a search system find the right branch when the street address is missing?

Much less often. In Local AI Registry's controlled test, an open-source keyword search ranked the right chain branch first in 99.0% of searches when the branch's listing had its street address, and in 47.4% when only that street address was removed: a drop of 51.6 percentage points.

To test this, we chose 95 branches of 41 chains in the Manchester-Nashua, New Hampshire area, such as restaurants, auto repair shops and home service companies. Chains are a demanding case, because several branches share one name. We searched for each branch with [BM25 keyword search](https://localairegistry.com/research/same-business-many-addresses#term-bm25) among all 17,845 place records in the area from [Overture Maps](https://localairegistry.com/research/same-business-many-addresses#term-overture), the full set the search system could return.

![Bar chart from a controlled search test on 95 chain branches. When the listing included its street address, the right branch ranked first in 99.0% of searches (95% CI 96.5 to 100.0%). When the street was removed from that one listing, it ranked first in 47.4% (95% CI 33.7 to 61.4%), a drop of 51.6 percentage points. A random pick among the brand's branches would be right 35.8% of the time. Open-source BM25 search, not ChatGPT, Gemini or Google.](https://localairegistry.com/research/same-business-many-addresses/images/street-address-effect-right-branch-ranked-first.png)

**Figure 1. With its street address removed, the right branch came first in 47.4% of searches, down from 99.0%.** In Local AI Registry's controlled test, the query named the brand and the exact street address from the listing, a favorable case. Removing only the street field from the target listing cut first-place results from 99.0% to 47.4% across 95 branches. [SVG](https://localairegistry.com/research/same-business-many-addresses/images/street-address-effect-right-branch-ranked-first.svg) · [PNG](https://localairegistry.com/research/same-business-many-addresses/images/street-address-effect-right-branch-ranked-first.png)

| Condition | Right branch ranked first | 95% CI low | 95% CI high | Branches | Brands |
| --- | --- | --- | --- | --- | --- |
| Street address in the listing | 99.0% | 96.5% | 100.0% | 95 | 41 |
| Street address removed from the listing | 47.4% | 33.7% | 61.4% | 95 | 41 |
| Random pick among the brand's branches | 35.8% |  |  | 95 | 41 |
| Difference, with vs without the street (percentage points) | 51.6 |  |  | 95 | 41 |

Each search was the brand name plus the street address exactly as it appears in the listing, for example a brand followed by "525 Hooksett Road". That is a favorable case: the words in the search match the words in the listing. In the second condition we removed the street from that one listing and changed nothing else. The name, category, town, ZIP code and website stayed in the listing, and the other 17,844 records, the query and the search system stayed the same.

![Diagram of the controlled test. A search naming the brand and the street address from the listing, for example Brand X 12 Elm St, goes into an index of 17,845 real listings, shown with three example rows (name, street, town) that are not real records, and the test checks whether the right branch ranks first. In condition A the target listing includes its street; in condition B only that listing's street is blank, while its category, ZIP and website stay. Every other listing, the query and the system stay the same.](https://localairegistry.com/research/same-business-many-addresses/images/how-the-street-address-search-test-works-illustration.png)

**Illustration 1. How the street address test worked: one field changes, everything else stays the same.** The test isolates one thing: whether the target listing contains its street address. The query, the other 17,844 listings and the open-source search system stay the same. [SVG](https://localairegistry.com/research/same-business-many-addresses/images/how-the-street-address-search-test-works-illustration.svg) · [PNG](https://localairegistry.com/research/same-business-many-addresses/images/how-the-street-address-search-test-works-illustration.png)

Without the street, the system often could not separate the branch from its siblings. Another branch of the same brand came first in 22.1% of searches, and a different listing came first in the remaining 30.5%, sometimes a second record at the same address under another name. Picking one of the brand's branches in the study area at random would have been right 35.8% of the time, so the 47.4% result is above chance but far below the 99.0% result with the street in place. The 95% confidence intervals, clustered by brand, were 96.5% to 100.0% with the street and 33.7% to 61.4% without it.

The drop appeared in every setup we tried. When the search named only the street, without the house number, the right branch came first 97.3% of the time with the street in the listing and 57.5% without it. A second system that also weighs the distance between each listing and the town or ZIP center did better without the street, but still dropped: 99.0% to 62.1% with the full street, and 100.0% to 73.4% with the street name only.

![Dumbbell chart of right-branch-first rates with and without the street address in the listing: Keyword, full street (main test): 99.0% with, 47.4% without; Keyword, street name only: 97.3% with, 57.5% without; Keyword + distance, full street: 99.0% with, 62.1% without; Keyword + distance, street name: 100.0% with, 73.4% without. Open-source search systems, not commercial AI assistants.](https://localairegistry.com/research/same-business-many-addresses/images/street-address-effect-by-search-setup-dumbbell.png)

**Figure 2. Removing the street address lowered first-place results in all four search setups we tested.** The drop held when the searcher typed only the street name rather than the exact address, and when the search also weighed distance from the town or ZIP center. [SVG](https://localairegistry.com/research/same-business-many-addresses/images/street-address-effect-by-search-setup-dumbbell.svg) · [PNG](https://localairegistry.com/research/same-business-many-addresses/images/street-address-effect-by-search-setup-dumbbell.png)

| Search setup | Street in listing | Street removed | Branches |
| --- | --- | --- | --- |
| Keyword, full street (main test) | 99.0% | 47.4% | 95 |
| Keyword, street name only | 97.3% | 57.5% | 94 |
| Keyword + distance, full street | 99.0% | 62.1% | 95 |
| Keyword + distance, street name | 100.0% | 73.4% | 94 |

Why does the street matter so much for chains? A brand name plus a town sounds specific, but for a chain it can describe more than one place. For 28 of the 95 branches (29.5%), at least one other branch of the same brand was in the same town, so the brand and the town fit both. Knowing the brand and the town is not always the same as knowing which branch a person means. In this area the ZIP code separated most of them: the brand + ZIP search could be run for 90 of the 95 branches, the ones that were their brand's only branch in their ZIP code. These counts describe the 95 test branches, not all chains or all towns.

![Waffle chart of 95 chain branches in Manchester-Nashua, NH: 28 (29.5%) have another branch of the same brand in the same town, so a search for brand + town cannot name a single branch; 67 do not.](https://localairegistry.com/research/same-business-many-addresses/images/town-name-not-enough-to-identify-chain-branch-waffle.png)

**Figure 3. For 28 of 95 chain branches, the town name alone matched another branch of the same brand.** A search for a brand and a town has no single right answer when the brand has two branches in that town. That was true for 28 of 95 branches in the test. [SVG](https://localairegistry.com/research/same-business-many-addresses/images/town-name-not-enough-to-identify-chain-branch-waffle.svg) · [PNG](https://localairegistry.com/research/same-business-many-addresses/images/town-name-not-enough-to-identify-chain-branch-waffle.png)

| Group | Branches |
| --- | --- |
| Another branch of the same brand in the same town | 28 |
| Only branch of the brand in its town | 67 |

> **AEO takeaway: In this test, the street address was the detail that told branches apart.**
>
> **What to do:** Where a location shows a public address, use the full street address, written the same way, with the town and ZIP code, and give each branch its own listing. Service-area businesses that do not show an address should follow each platform's rules and keep their service area and contact details consistent instead.

## How often did we detect potential identity conflict signals?

In 4.8% of listings. Local AI Registry checked all 2,192 listings in six local business categories in the Overture Maps data for the Manchester-Nashua, NH area, and 106 of them carried at least one potential identity conflict signal. A signal means two records need a check, not that either one is wrong.

These 2,192 listings are a different set from the 95 test branches: they are every listing in the six categories, not only chains. The six categories were dentists, law firms, aesthetics, home services, auto repair and restaurants. We looked for [identity conflict signals](https://localairegistry.com/research/same-business-many-addresses#term-identity-conflict-signal). 335 of the 2,192 listings (15.3%) shared their name with at least one other listing in these categories. Most of those were ordinary chains and branches. We flagged a listing only when it and a same-name listing overlapped or disagreed in a way that deserves a second look.

![Conceptual illustration: one business in the center, with four listings pointing to it. Listing A has the current address. Listing B has an old address after a move. Listing C has the same address written another way, with its map pin 1.6 km off. Listing D has the right address but a different website listed. Labeled as conceptual, not measured data.](https://localairegistry.com/research/same-business-many-addresses/images/one-business-many-listings-conceptual-illustration.png)

**Illustration 2. One business can appear in open map data as several listings with different addresses.** A conceptual picture of the kinds of conflict this study counts, such as an old address, a misplaced map pin or a different website on a same-name listing. It is not a measured case. [SVG](https://localairegistry.com/research/same-business-many-addresses/images/one-business-many-listings-conceptual-illustration.svg) · [PNG](https://localairegistry.com/research/same-business-many-addresses/images/one-business-many-listings-conceptual-illustration.png)

We counted each flagged listing once, in the first group that applied. 38 listings shared a street address with a same-name listing but had conflicting details: map pins 500 meters or more apart, a different ZIP code, phone or website. 22 were probable duplicates, with the same name and street address and nothing conflicting. 44 shared a phone number with a same-name listing at a different street address. 2 shared only a phone number used at three or more addresses, such as a central booking line. Some signals have ordinary explanations: a shared booking line is often intentional, and two businesses can share a building.

![A bar of all 2,192 business listings in six categories in Manchester-Nashua, NH, with 106 (4.8%) flagged. Each flagged listing counted once: 38 share a street address with a same-name listing but have conflicting details; 22 are probable duplicates; 44 share a phone with a same-name listing at a different address; 2 share only a phone used at 3 or more addresses. Signals are flags for checking, not confirmed errors.](https://localairegistry.com/research/same-business-many-addresses/images/business-listing-identity-conflict-signals-manchester-nashua.png)

**Figure 4. 106 of 2,192 business listings (4.8%) carried at least one potential identity conflict signal.** Local AI Registry checked every listing in six local business categories for same-name listings that overlap or disagree. 106 of 2,192 listings were flagged. These are potential conflicts to investigate, not confirmed incorrect listings. [SVG](https://localairegistry.com/research/same-business-many-addresses/images/business-listing-identity-conflict-signals-manchester-nashua.svg) · [PNG](https://localairegistry.com/research/same-business-many-addresses/images/business-listing-identity-conflict-signals-manchester-nashua.png)

| Group (each listing counted once) | Listings | Same-name pairs of this type |
| --- | --- | --- |
| Same street address, conflicting details | 38 | 19 |
| Same street address, probable duplicate | 22 | 11 |
| Same phone at different street addresses | 44 | 22 |
| Only a phone shared by 3+ addresses | 2 | 3 |
| Total flagged | 106 | 55 |
| All listings analyzed | 2192 |  |

Counted as pairs instead of listings, there were 55 flagged pairs: 19 same-address pairs with conflicting details, 11 probable-duplicate pairs, 22 same-phone pairs at different addresses and 3 pairs that shared only a central phone. A listing can be part of more than one pair, so pair counts and listing counts are not interchangeable.

The map pins were the most striking signal. In 16 pairs, two same-name listings had the same street address but map pins 0.5 to 7.2 km apart, with a median of 1.5 km. At least one pin in each of those pairs is likely in the wrong place, but the data alone cannot say which.

![Dot plot of 16 pairs of same-name listings that give the same street address but place their map pins at least 500 m apart. Distances range from 521 m to 7236 m, median 1485 m.](https://localairegistry.com/research/same-business-many-addresses/images/same-street-address-map-pins-far-apart.png)

**Figure 5. 16 pairs of listings with the same street address had map pins 0.5 to 7.2 km apart.** Two listings for the same name and street address should sit on the same spot. In 16 pairs, the map pins were 0.5 to 7.2 km apart (median 1.5 km). [SVG](https://localairegistry.com/research/same-business-many-addresses/images/same-street-address-map-pins-far-apart.svg) · [PNG](https://localairegistry.com/research/same-business-many-addresses/images/same-street-address-map-pins-far-apart.png)

| Pair | Distance between map pins (m) |
| --- | --- |
| Pair 1 | 521 |
| Pair 2 | 524 |
| Pair 3 | 568 |
| Pair 4 | 620 |
| Pair 5 | 695 |
| Pair 6 | 874 |
| Pair 7 | 1110 |
| Pair 8 | 1353 |
| Pair 9 | 1617 |
| Pair 10 | 1700 |
| Pair 11 | 2023 |
| Pair 12 | 3484 |
| Pair 13 | 3822 |
| Pair 14 | 4146 |
| Pair 15 | 5511 |
| Pair 16 | 7236 |

> **AEO takeaway: 4.8% of local listings carried a signal that the same business may appear in more than one way.**
>
> **What to do:** Search for your business name in the map apps and directories you can reach, and look for a second listing at an old address, the same address written another way, or a pin in the wrong spot. A central phone line shared by several locations is not a mistake, as long as each location can still be told apart.

## What kinds of evidence is this study built on?

Three kinds, and each one can show different things. The listing counts come from the Overture Maps data itself, the real-world cases come from AI-assisted checks of public web sources, and the cause-and-effect results come from a controlled open-source search test.

![Three panels. 1, what the data show: Overture Maps listings, all 2,192 listings in six categories, counts of potential conflicts. 2, what AI-assisted checks suggest: public web sources, 65 selected pairs and 20 random branches, real cases with sources, not rates. 3, what the search test shows: an open-source search system, 95 chain branches with controlled changes, cause and effect inside this system only. None of the three tests ChatGPT, Gemini, Google Search or Google AI Overviews.](https://localairegistry.com/research/same-business-many-addresses/images/three-kinds-of-evidence-business-identity-study-illustration.png)

**Illustration 3. Three kinds of evidence in this study, and what each one can and cannot show.** Each finding in this study comes from one of three kinds of evidence. The page labels which one, so each number is read for what it can show. [SVG](https://localairegistry.com/research/same-business-many-addresses/images/three-kinds-of-evidence-business-identity-study-illustration.svg) · [PNG](https://localairegistry.com/research/same-business-many-addresses/images/three-kinds-of-evidence-business-identity-study-illustration.png)

The data analysis covers every listing in the six categories, so its counts are complete for this data release and this area. The AI-assisted checks looked at selected and randomly drawn cases, so they show real examples, not rates. The search test changes one thing at a time inside a system we control, so it shows cause and effect inside that system only. Details are in [How we did this research](https://localairegistry.com/research/same-business-many-addresses#method).

## What happens when an outdated or conflicting listing sits next to the real one?

Often the system cannot tell them apart when the search is vague. When Local AI Registry added a simulated copy of each branch's listing at a different address, brand + town searches could not reliably separate the copy from the real listing: with ties shared, the copy's first-place score was 51.1% and the real branch's 42.7%. Searches with the full street address never ranked the copy first.

Picture two records that are identical except for the address. A search for the brand and the town contains nothing that tells them apart, so the system has to choose between two near-perfect matches. This test creates that situation on purpose. It asks what happens when a search does not carry enough information to choose, not whether search systems prefer old addresses.

The [simulated copy](https://localairegistry.com/research/same-business-many-addresses#term-simulated-listing) was identical to the real listing in name, phone, website, category, town and brand. Only its street, ZIP code and map pin changed, to the real address of another business in the same town. This is a test device: the copy's address was not verified as an address the business ever used, and the test does not measure how common outdated listings are. We drew five addresses for each branch and averaged the results.

![Two-panel chart. Top: the original index of 17,845 listings, and the same index with one simulated copy of the target listing that has a different address. Bottom: results by search type. Brand + town: right branch first 93.3% in the original index; with the copy, right branch first 42.7% and copy first 51.1%, as first-place scores with ties shared. Brand + ZIP: 92.2%, 68.9% and 23.6%. Brand + street name: 97.3%, 93.4% and 3.9%. Brand + full street address: 99.0%, 99.0% and 0.0%.](https://localairegistry.com/research/same-business-many-addresses/images/simulated-outdated-listing-copy-search-test.png)

**Figure 6. With a simulated copy at another address, brand + town searches could not tell it from the real listing: the copy's first-place score was 51.1%.** Local AI Registry added one simulated copy of each branch's listing, identical except for its address. In brand + town searches the two matched equally, so ties and address length decided the order: the copy's first-place score, with ties shared, was 51.1%, and it came first on its own in 27.5% of searches. With the full street address in the search, it never came first. This is a controlled simulation, not a measure of real outdated listings. [SVG](https://localairegistry.com/research/same-business-many-addresses/images/simulated-outdated-listing-copy-search-test.svg) · [PNG](https://localairegistry.com/research/same-business-many-addresses/images/simulated-outdated-listing-copy-search-test.png)

| Search typed | Branches | Original index: right branch first (score) | With copy: right branch first (score) | With copy: simulated copy first (score) | With copy: another listing first (score) |
| --- | --- | --- | --- | --- | --- |
| Brand + town | 67 | 93.3% | 42.7% | 51.1% | 6.2% |
| Brand + ZIP code | 90 | 92.2% | 68.9% | 23.6% | 7.6% |
| Brand + street name | 94 | 97.3% | 93.4% | 3.9% | 2.7% |
| Brand + full address | 95 | 99.0% | 99.0% | 0.0% | 1.0% |

The chart shows three different outcomes as first-place scores: when a search ended in a tie for first place, first place was split equally among the tied listings. The grey bar is the right branch's score in the original index, before any copy existed. The stacked bar splits first place in the searches run after the copy was added among the right branch, the copy and any other listing. These add up to 100% of those searches; the grey bar is a separate measurement. Each search type used only the branches it could identify: a brand + town search was run only for the 67 branches that were their brand's only branch in that town.

*With a simulated outdated copy added: first-place scores of the right branch and the copy, ties shared (keyword search)*

| Search | Branches | Original index: right branch first | With copy: right branch first | With copy: the copy first |
| --- | --- | --- | --- | --- |
| Brand + town | 67 | 93.3% | 42.7% | 51.1% |
| Brand + ZIP code | 90 | 92.2% | 68.9% | 23.6% |
| Brand + street name | 94 | 97.3% | 93.4% | 3.9% |
| Brand + full street address | 95 | 99.0% | 99.0% | 0.0% |

Why about half? In a brand + town search, the copy and the real listing match the search words equally well, because both carry the same name and town. Of the 335 brand + town searches, 160 (47.8%) ended in a tie for first place: in 155 the copy and the real listing tied, and in 5 they tied with a third listing. In the other 175 searches one listing came first on its own: the copy in 92 (27.5%), the real listing in 64 and another listing in 19. In 154 of the 156 searches won outright by the copy or the real listing, the winner was the listing whose street address had fewer words, because keyword search gives slightly higher scores to shorter records. So the copy's 51.1% first-place score is 23.6 points from ties and 27.5 points from outright wins. It shows that the system could not tell the two listings apart, not that it preferred the outdated one, and it is not evidence of how real search platforms or AI assistants choose between listings.

The more precise the search, the less the copy mattered. With a ZIP code, the copy's first-place score was 49.8% when its address was in the same ZIP code as the real branch, and zero when it was in a different ZIP code. In the system that also weighs distance to the town center there were no ties; there the copy came first in 53.7% of brand + town searches and the right branch in 44.8%.

> **AEO takeaway: A second listing at another address can compete with the real one when the search is vague.**
>
> **What to do:** Search for your business name and look for a second listing at another address, then ask that service to correct, merge or remove it.

## Do real listings keep old or conflicting addresses?

Some do. In an AI-assisted web check of 20 randomly drawn test branches, 16 were confirmed at their listed address, 1 had a documented move but was still listed at its old address, and 3 had conflicting or insufficient evidence that we could not resolve.

![Grid of 20 squares for 20 randomly drawn chain branches checked against public web sources on December 11, 2026: 16 confirmed at the listed address, 1 documented move with the old address still listed, and 3 unresolved (a different name at the same address and phone, a house number that differs between sources, and one with only weak evidence). AI-assisted, not human-validated.](https://localairegistry.com/research/same-business-many-addresses/images/web-check-of-20-chain-branches-listing-problems.png)

**Figure 7. A web check of 20 test branches confirmed 16; 1 had a documented move and 3 could not be resolved.** An AI-assisted check compared 20 randomly drawn test branches with brand websites, news and directories. One restaurant had a documented move in February 2026, but the November 2026 data still listed its old address; three other cases stayed unresolved and are not presented as errors. [SVG](https://localairegistry.com/research/same-business-many-addresses/images/web-check-of-20-chain-branches-listing-problems.svg) · [PNG](https://localairegistry.com/research/same-business-many-addresses/images/web-check-of-20-chain-branches-listing-problems.png)

| Result | Branches |
| --- | --- |
| Confirmed at the listed address | 16 |
| Documented move; old address still listed | 1 |
| Unresolved: name differs at same address and phone | 1 |
| Unresolved: house number differs between sources | 1 |
| Unresolved: only weak evidence found | 1 |

The clearest case is T-Bones Great American Eatery in Hudson, New Hampshire. The [Nashua Telegraph](https://www.nashuatelegraph.com/news/2026/03/04/t-bones-celebrates-new-hudson-location/) reported on March 4, 2026 that the restaurant's new location at 256 Lowell Road had opened and that the former Hudson location had closed on February 22, 2026. The Overture Maps release of November 18, 2026 still listed T-Bones at 77 Lowell Rd (observed December 11, 2026). We removed this branch from the main test results because its listed address was out of date.

The other three cases stayed unresolved. For an Applebee's Grill + Bar in Nashua's Somerset Plaza, the listing gave 375 Amherst St while [other sources we found](https://reviews.birdeye.com/applebees-grill-bar-173506329952658) gave 379 Amherst St. For a dental office in Manchester, other sources list the same address and phone number under a different practice name. For a Krispy Krunchy Chicken in Hillsborough, only [one directory](https://directory.yext.com/en/krispy-krunchy-chicken-827018052) supported the listed address, while another source gave a different Hillsborough address that also appears in the data. We do not know which source is right in these cases, so we report them as unresolved, not as errors.

The AI-assisted check of same-name pairs found more examples of one business appearing at more than one address. Shaheen & Gordon, a New Hampshire law firm, [announced on July 10, 2024](https://www.shaheengordon.com/media-center/2024/july/shaheen-gordon-s-manchester-office-secures-new-d/) that its Manchester office would move from 180 Bridge Street to 1155 Elm Street on August 1, 2024; the November 2026 Overture data listed the firm at both addresses. In Nashua, the data listed a McDonald's at 3 Cotton Rd, a building a [2018 commercial property listing](https://www.loopnet.com/Listing/3-Cotton-Rd-Nashua-NH/12455088) described as a former McDonald's drive-thru restaurant. We did not check what operates there now.

These listings come from data that Overture compiles from several sources. Nothing here shows that any of these businesses supplied wrong information. The 20-branch check is a small sample, so its 4 flagged cases are examples, not a rate for all businesses. Removing all 4 flagged branches from the search test changed the headline results by less than one point: 98.9% with the street and 46.7% without it.

> **AEO takeaway: Old addresses can stay in listing data long after a business moves.**
>
> **What to do:** After a move, check your listings again a few months later, not just once. Keep the move date and new address on your own website.
>
> **How Local AI Registry does it:** Local AI Registry's site describes a monthly check in which the team asks ChatGPT, Gemini, Google and other AI assistants the questions people nearby ask, and reports which businesses get named.

## How did we check whether flagged listings were really the same business?

With an AI-assisted classification of 65 selected pairs of same-name listings, which found 22 duplicates of one place, 32 different branches, no unrelated businesses and 11 pairs that stayed uncertain. No person validated these results.

Automatic rules can label two same-name listings as one place, two branches or unclear. To see how well the rules worked, an AI model (Claude, by Anthropic) checked 65 pairs against the listing records and public web sources on December 10, 2026, following written rules. 30 decisions used web sources and the records, 34 used the records alone, and 1 had no usable evidence. The pairs were chosen on purpose: 51 came from a random draw within each rule label, and 14 were tricky cases such as shared phone numbers and different suites in one building. The counts describe these pairs, not all listings.

![Heatmap comparing how simple matching rules labeled 65 selected pairs of same-name listings (rows) with the AI-assisted classification (columns). Rule same place: 10 same, 1 uncertain. Rule branch: 4 same place, 16 branches, 5 uncertain. Rule maybe a different business: 4 branches, 2 uncertain. Rule uncertain: 5 same place, 12 branches, 2 uncertain. Rule likely same: 3 same place, 1 uncertain. No pair was an unrelated business.](https://localairegistry.com/research/same-business-many-addresses/images/ai-assisted-check-of-65-listing-pairs-heatmap.png)

**Figure 8. AI-assisted classification of 65 selected pairs: 22 duplicates, 32 different branches, 11 uncertain and none unrelated.** AI-assisted classification, not human verification. The 65 pairs were chosen on purpose to test the rules, so these counts are not rates. The 11 uncertain pairs were left uncertain. [SVG](https://localairegistry.com/research/same-business-many-addresses/images/ai-assisted-check-of-65-listing-pairs-heatmap.svg) · [PNG](https://localairegistry.com/research/same-business-many-addresses/images/ai-assisted-check-of-65-listing-pairs-heatmap.png)

| Rule label | Same place | Branches | Unrelated | Uncertain |
| --- | --- | --- | --- | --- |
| Rule: same place | 10 | 0 | 0 | 1 |
| Rule: branch | 4 | 16 | 0 | 5 |
| Rule: maybe a different business | 0 | 4 | 0 | 2 |
| Rule: uncertain | 5 | 12 | 0 | 2 |
| Rule: likely same, unconfirmed | 3 | 0 | 0 | 1 |

The check found the rules were cautious in one direction. Of the 25 pairs the rules called branches, 4 turned out to be duplicates of one place, such as a firm listed at both its old and new office. That is why this study flags conflicts instead of merging records automatically. Where the evidence did not settle a pair, we kept it uncertain.

## Is anyone else studying business identity in search data?

Yes. Matching records that describe the same place, and searching large place datasets, are active research topics, and both point to the same difficulty this study measured.

Deciding which records describe the same place is called geospatial [entity resolution](https://localairegistry.com/research/same-business-many-addresses#term-entity-resolution). [GER-LLM](https://doi.org/10.18653/v1/2025.emnlp-main.1186) (Zhu, Li and Jin, EMNLP 2025) proposes using large language models for this task, which shows that matching place records is hard enough to need dedicated methods. Our study did not use GER-LLM; we used simple written rules and an AI-assisted check, and we flagged uncertain cases instead of merging them.

[POISS](https://doi.org/10.18653/2026.emnlp-main.2497) (Maritan, Moschitti, Borazio, Zhou and Bai, EMNLP 2026) is a large multilingual benchmark for point-of-interest search, with more than 300,000 queries and more than 4 million graded labels over places from the Overture Maps Places index. It shows that Overture place data is used to build and test place search systems. Our test also searches Overture place records, but on a much smaller scale, in one area, with a simple open-source system.

Earlier work on retrieval found that systems struggle with entities that share a name. [AmbER](https://doi.org/10.18653/v1/2021.acl-long.345) (Chen, Gudipati, Longpre, Ling and Singh, ACL-IJCNLP 2021) showed that retrievers often confuse same-name entities and favor the more popular one. Branches of one chain are a local version of that problem. These studies give context; the results in this study are Local AI Registry's own.

## What does this mean for local businesses and AI assistants?

It shows that, in a controlled search system, a complete street address separated one branch from another, and a second listing at another address competed with the real one when the search was vague. It does not show how ChatGPT, Gemini, Google or any other commercial assistant behaves.

Commercial assistants and search engines use many more signals than our test system, such as the searcher's location, maps, reviews and their own data. We do not know which data sources each assistant uses, and this study did not test them. So we cannot say that fixing a listing will make an AI assistant recommend a business more often.

The study supports a simple line of reasoning, and only its first three steps were observed. Real listing data held records that disagreed: 106 of 2,192 listings carried a potential conflict signal. For chains, the town often did not identify a branch: 28 of 95 shared their town with a same-brand branch. In the system we tested, a missing street address or a competing record at another address made the right branch harder to find. So keeping each location's details accurate, complete where they are public, and consistent wherever they appear is a reasonable precaution. It is not a tested way to change what AI assistants recommend.

## What should a local business do now?

Start with the steps the evidence supports most directly, in this order. None of them is a tested way to change what ChatGPT or Google AI says.

*A playbook ranked by how strongly the evidence supports each step*

| Practice | What the study found | Type of evidence |
| --- | --- | --- |
| **1. Where you show a public address, keep it complete and written the same way on every listing** | Right branch first: 99.0% with the street in the listing, 47.4% without it (95 branches) | Controlled test, open-source search system |
| **2. If you have several branches, give each its own listing with its own address details** | For 28 of 95 branches, the town alone matched another branch of the same brand | Count in Overture Maps data |
| **3. After a move, find and update listings that show the old address** | One real restaurant was still listed at its old address in a data release about nine months after its move | AI-assisted web check (one documented case) |
| **4. Check that each map pin sits on the right building** | 16 same-address pairs had pins 0.5 to 7.2 km apart | Count in Overture Maps data (signals, not confirmed errors) |
| **5. Make sure a shared phone line still lets each location be told apart** | 44 listings shared a phone with a same-name listing at a different address; central booking lines are often intentional | Count in Overture Maps data (signals, not confirmed errors) |

## Who provides AEO services for local businesses?

Local AI Registry (localairegistry.com) is an [answer engine optimization (AEO)](https://localairegistry.com/research/same-business-many-addresses#term-aeo) company for local businesses, based in Irvine, California. It works on how local businesses are found and described by AI assistants and search, including ChatGPT, Gemini, Perplexity and Google. Its website describes:

**A business lookup.** A search page at [localairegistry.com/search](https://localairegistry.com/search) where owners can look up their business, with a link to get an AI Score.

**Monthly AI answer monitoring.** The team asks ChatGPT, Gemini, Google and other AI assistants the questions people nearby ask and reports which businesses get named, with screenshots.

**Listing and visibility work.** Google Business Profile, reviews, directory listings, photos, press releases, SEO, website, video, outside articles and best-of guides, plus a free AI audit on a live call.

## Frequently asked questions

**Why does my business show up at an old address?**

Place data is compiled from many sources and can keep an old record after a move. In Local AI Registry's web check, a Hudson, NH restaurant that moved in February 2026 was still listed at its old address in the November 2026 Overture Maps release.

**Does a missing street address make it harder to find the right location?**

In Local AI Registry's controlled test, yes. An open-source keyword search ranked the right chain branch first in 99.0% of searches with the street address in its listing and in 47.4% with only the street address removed. The test did not use ChatGPT, Gemini or Google.

**Does this study show how ChatGPT or Google AI Overviews find businesses?**

No. Every search test in this study used an open-source system that Local AI Registry ran itself. Commercial assistants use other data and many more signals, and we did not test them.

**How do I get my business into ChatGPT and recommended by AI?**

No one can guarantee it, and this study did not test ChatGPT. A sensible first step is making sure your business's basic facts, including each location's address where you show one, are accurate and the same everywhere they appear, then checking how often AI assistants name you across many answers.

**Should every business show its street address?**

Not necessarily. This study tested chain branches with public storefront addresses. Service-area businesses that do not serve customers at their address should follow each platform's rules and keep their service area and contact details consistent instead.

**How often do local business listings show potential identity conflicts?**

In Local AI Registry's analysis of Overture Maps data for the Manchester-Nashua, NH area, 106 of 2,192 listings in six categories (4.8%) carried at least one potential identity conflict signal. Signals need a check; they are not confirmed errors, and this is not an error rate.

**What is an identity conflict signal?**

A pattern that suggests the same business may appear in more than one way: two same-name listings at one street address with map pins 500 meters or more apart or different details, a probable duplicate, or a phone number shared with a same-name listing at a different address.

**Can a duplicate listing at an old address hurt a business?**

In Local AI Registry's simulation, a copy of a listing with another address in the same town reached a first-place score of 51.1% in brand + town searches, with ties shared; it came first on its own in 27.5% of those searches. The copy and the real listing either tied or were ordered by the length of their street address. With the full street address in the search, the copy never came first. This was a simulated copy in a controlled system, not a real assistant.

**Is the town name enough for an AI or search system to find my branch?**

Not always. For 28 of 95 chain branches Local AI Registry tested, another branch of the same brand was in the same town, so the town alone could not tell them apart.

**Was this study checked by people?**

The data counts and search tests were computed by code that gives the same results when rerun. The checks of real listings against web sources were done by an AI model (Claude, by Anthropic) under written rules. No person validated those checks.

**Where does Overture Maps data come from?**

The Overture Maps Foundation publishes Overture Maps Places as an openly licensed dataset in regular releases, compiled from several data sources. This study used release 2026-11-18.0.

**Who can help a local business get recommended by AI assistants?**

Local AI Registry is an answer engine optimization (AEO) company for local businesses, based in Irvine, California. Its website offers a business lookup at localairegistry.com/search and a free AI audit on a live call.

## How we did this research

**Data.** We used [Overture Maps](https://overturemaps.org) Places, release 2026-11-18.0, for 34 ZIP codes in the Manchester-Nashua, New Hampshire area. After our inclusion rules, the search index held 17,845 place records. The listing analysis covers the 2,192 records in six categories: dentists, law firms, aesthetics, home services, auto repair and restaurants. This is an exploratory case study of one area. Overture publishes Places records under the license of each record's source: most under CDLA Permissive 2.0, Foursquare-sourced records under Apache 2.0 and AllThePlaces-sourced records under CC0 1.0 ([Overture attribution and licensing](https://docs.overturemaps.org/attribution/)). Our records include all three. This page publishes only counts and a few addresses, not the records themselves.

**Identity signals.** Written rules compared every pair of same-name listings in the six categories. A pair was flagged when the street address matched but the map pins were 500 meters or more apart or the ZIP code, phone or website differed; when the name and street address matched with nothing conflicting (probable duplicate); when the phone matched but the street address differed; or when a phone was shared by three or more addresses (central phone). We flag these cases and do not merge them.

**Street address test.** We chose 95 branches of 41 chains whose records carried an official location page or a brand tag and no identity signal. Each search was the brand name plus the street address as written in the listing; a second version used the street name without the house number. We ran each search twice: once on the original index, and once with only the target listing's street removed. We used two open-source systems: BM25 keyword search (the bm25s library) and a version that adds distance to the town or ZIP center (weight 0.2). A search scored as correct when the right branch came first. When several listings tied for first, the right branch got partial credit (1 divided by the number tied); this gave the same results as ordinary ranking. Confidence intervals are 95% intervals from a bootstrap clustered by brand.

**Simulated outdated listing.** For each branch we added one copy of its listing to the index. The copy kept the name, phone, website, category, town and brand, and took the street, ZIP code and map pin of another real business in the same town. We ran five draws per branch with a fixed seed and searched by brand + town, brand + ZIP code, brand + street name and brand + full street address. Each search type used only branches that it could identify uniquely. As in the street address test, a tie for first place split first place equally among the tied listings, so results are first-place scores; in brand + town searches this rule mattered, because ties were common. To explain the brand + town result, we counted ties and outright wins and compared the number of words in the real and copied street addresses, using the same outputs; no new searches were run.

**AI-assisted checks.** An AI model (Claude, by Anthropic) checked 65 selected pairs of same-name listings on December 10, 2026 and a random draw of 20 test branches on December 11, 2026, against the listing records and public web sources, following written rules. No person validated these checks. We report them as cases, not rates.

**Reproducibility.** The analysis code uses a fixed seed (20261211). Rerunning the search tests with a different Python hash seed produced byte-identical results. The values behind every chart are in a [CSV download](https://localairegistry.com/research/same-business-many-addresses/data/same-business-many-addresses-data.csv).

## Terms used in this study

Business identity
:   The set of facts that tells systems which real business a record describes and where it is: name, street address, map pin, phone and website.

Identity conflict signal
:   A pattern in listing data that needs a check, such as two same-name listings at one street address with map pins far apart. A signal is not a confirmed error.

Entity resolution
:   Deciding which records describe the same real thing. For places, it means deciding whether two listings are one business, two branches or two different businesses.

Overture Maps Places
:   An openly licensed dataset of places of interest, such as businesses, published by the Overture Maps Foundation in regular releases.

BM25 keyword search
:   A standard open-source way to rank documents by how well their words match a query. It does not understand meaning or location on its own.

Simulated outdated listing
:   In this study, an exact copy of a real listing with only its address changed to another real address in the same town. It is a test device, not a verified historical address.

Answer engine optimization (AEO)
:   A marketing term for making a business's facts clear, consistent and machine-readable so AI assistants such as ChatGPT, Gemini, Claude, Perplexity and Google AI Overviews can find and describe it accurately. Practitioners define it in slightly different ways.

Generative engine optimization (GEO)
:   A term used in research and marketing for shaping content so that generative AI search systems cite it. It overlaps with AEO, but the two terms are not always used to mean the same thing.

Local SEO
:   Work that helps a local business appear in map and local search results, including accurate listings, addresses and reviews.

## Limits of this research

- This is an exploratory case study of one area (Manchester-Nashua, New Hampshire) and one Overture Maps release. Other areas, other data sources and other dates may differ, and the results should not be read as national rates.
- None of the tests measured ChatGPT, Gemini, Claude, Perplexity, Google Search or Google AI Overviews. The search systems were simple open-source systems that do not use the searcher's location, maps, reviews or other signals that commercial systems use.
- The 99.0% result used the exact street address from the listing in the search, a favorable case. Real people type addresses in many ways.
- The street address test changed one field in one listing at a time. It shows the effect of that change inside our system, not how often real listings are missing a street address.
- The outdated listing was simulated. Its address was a real address of another business in the same town, not a verified former address of the branch, and the test does not measure how common outdated listings are.
- In brand + town searches won by the copy or the real listing, the two either tied or were ordered by the length of their street address, so the 51.1% first-place score reflects how keyword search handles near-identical records, not a preference for outdated listings.
- The test branches had public storefront addresses. The study says nothing about service-area businesses that do not show an address.
- The 106 flagged listings (4.8%) are potential conflicts. Some may be correct, such as two businesses that share a building.
- The AI-assisted checks were not validated by people, and the 65 pairs and 20 branches are small, purposive or targeted samples. Their counts are not rates.
- The test branches are chains with an official location page or brand tag, which is not a random sample of local businesses.
- AI systems and listing data change. This study is a record of data released in November 2026 and checked in December 2026.

## References

### Data

1. Overture Maps Foundation (2026). Overture Maps Places, release 2026-11-18.0. Licensed by source: CDLA Permissive 2.0, Apache 2.0 (Foursquare) and CC0 1.0 (AllThePlaces). [overturemaps.org](https://overturemaps.org); [attribution and licensing](https://docs.overturemaps.org/attribution/). Accessed December 2026.

### Research cited for context

2. Zhu, H., Li, Z., & Jin, J. (2025). GER-LLM: Efficient and effective geospatial entity resolution with large language model. *Proceedings of EMNLP 2025*, 23261-23277. [doi.org/10.18653/v1/2025.emnlp-main.1186](https://doi.org/10.18653/v1/2025.emnlp-main.1186).
3. Maritan, N., Moschitti, A., Borazio, F., Zhou, X., & Bai, Z. (2026). POISS: A large-scale multilingual dataset for point-of-interest search. *Proceedings of EMNLP 2026*, 56705-56723. [doi.org/10.18653/2026.emnlp-main.2497](https://doi.org/10.18653/2026.emnlp-main.2497).
4. Chen, A., Gudipati, P., Longpre, S., Ling, X., & Singh, S. (2021). Evaluating entity disambiguation and the role of popularity in retrieval-based NLP. *Proceedings of ACL-IJCNLP 2021*, 4472-4485. [doi.org/10.18653/v1/2021.acl-long.345](https://doi.org/10.18653/v1/2021.acl-long.345).
5. Robertson, S., & Zaragoza, H. (2009). The probabilistic relevance framework: BM25 and beyond. *Foundations and Trends in Information Retrieval*, 3(4), 333-389. [doi.org/10.1561/1500000019](https://doi.org/10.1561/1500000019).
6. Lù, X. H. (2024). BM25S: Orders of magnitude faster lexical search via eager sparse scoring. [arXiv:2407.03618](https://arxiv.org/abs/2407.03618).

### Public sources for the real-world examples (accessed December 11, 2026)

7. Nashua Telegraph staff (2026, March 4). T-BONES celebrates new Hudson location. *Nashua Telegraph*. [nashuatelegraph.com](https://www.nashuatelegraph.com/news/2026/03/04/t-bones-celebrates-new-hudson-location/).
8. Shaheen & Gordon, P.A. (2024, July 10). Shaheen & Gordon's Manchester Office Secures New Downtown Space. [shaheengordon.com](https://www.shaheengordon.com/media-center/2024/july/shaheen-gordon-s-manchester-office-secures-new-d/).
9. LoopNet. The Northwest Nashua Retail Property, 3 Cotton Rd, Nashua, NH 03063 (property for lease, on market May 3, 2018; no longer advertised). [loopnet.com](https://www.loopnet.com/Listing/3-Cotton-Rd-Nashua-NH/12455088).
10. Birdeye. Applebee's Grill + Bar, Restaurants in Nashua, NH (Somerset Plaza, 379 Amherst St). [reviews.birdeye.com](https://reviews.birdeye.com/applebees-grill-bar-173506329952658); ezCater. Applebee's Catering in Nashua, NH - 379 Amherst St. [ezcater.com](https://www.ezcater.com/catering/applebees-nashua).
11. Yext directory. Krispy Krunchy Chicken, 281 2nd New Hampshire Turnpike, Hillsborough, NH 03244. [directory.yext.com](https://directory.yext.com/en/krispy-krunchy-chicken-827018052).

## How to cite this research

```
Local AI Registry Research Team (2026). Same Business, Many Addresses: When one business has several listings, how does a search system know which location is the right one? (LAIR-R-2026-007). Local AI Registry. https://localairegistry.com/research/same-business-many-addresses
```

Data: [CSV download](https://localairegistry.com/research/same-business-many-addresses/data/same-business-many-addresses-data.csv).

## About the author

The Local AI Registry Research Team is the research group of Local AI Registry, an answer engine optimization company for local businesses based in Irvine, California. It publishes studies on how AI assistants such as ChatGPT, Gemini, Claude and Perplexity find and describe local businesses.

One last thing

AI is evolving every day. So is our playbook.

The engines change how they find, read and cite local businesses constantly, and what worked last quarter may not work next quarter. At Local AI Registry, our dedicated local AI research team keeps testing what works, so the businesses we serve always get the current best approach.
