---
title: "The Booking Gap in the Age of ChatGPT Skydive: What 1,222 med spa home pages reveal about online booking infrastructure"
author: Local AI Registry Research Team
publisher: Local AI Registry (https://localairegistry.com)
date: 2026-12-16
canonical: https://localairegistry.com/research/booking-gap-chatgpt-skydive
license: CC BY 4.0
---

[Local AI Registry](https://localairegistry.com) › [Research](https://localairegistry.com/research) › The Booking Gap

Local AI Registry research · Published December 16, 2026

# The Booking Gap in the Age of ChatGPT Skydive

*What 1,222 med spa home pages reveal about online booking infrastructure*

By the [Local AI Registry Research Team](https://localairegistry.com/research/booking-gap-chatgpt-skydive#authors)

AI assistants are starting to act, not only answer. On December 14, 2026, OpenAI introduced [ChatGPT Skydive](https://openai.com/index/meet-skydive/), a feature of the ChatGPT desktop app for Mac that can see the screen and operate the computer for a person [[1]](https://localairegistry.com/research/booking-gap-chatgpt-skydive#ref-1). Computer-use agents like Skydive raise a practical question for local businesses: what happens beyond the recommendation, when an agent is asked to open a business's website and take the next step?

Local AI Registry calls the distance between being recommended and having a working path to an appointment the **booking gap**. This study is our original contribution to that question: an empirical audit of med spa websites in four US metro areas, made with a conventional research crawler and inspired by the arrival of tools like Skydive. It is not a performance evaluation of Skydive or of any other AI agent, and it does not measure booking success or conversion rates.

The short answer

83.9% of the 1,222 med spa home pages our research crawler could read showed a booking button or link. Following the first booking link on a random sample of 160 of those 1,025 pages, Local AI Registry estimates that 25% (95% CI 18 to 33%) led to a page showing online scheduling. Including those, 51.6% reached a booking platform or scheduling page of some kind, 20.8% reached a form, an information page or a phone or email link, and 27.6% could not be reached or classified (these three groups add to 100%). The audit covered 1,834 listed website addresses in Tampa, Phoenix, Denver and Manchester-Nashua; 125 of the listed domains did not resolve in DNS on the day of the check. The study was inspired by ChatGPT Skydive but did not test it or any other AI agent.

- **83.9%** of 1,222 readable med spa home pages showed a booking button or link
- **25%** of those pages' first booking links reached online scheduling (estimate, random sample of 160)
- **125** listed med spa domains did not resolve in DNS on December 16, 2026

## What this study asks

This study asks three questions about the websites behind med spa listings, the part of the booking path a business controls directly:

1. Do the websites listed for med spas load, and can a rule-following crawler read them?
2. How many of those home pages show a booking button or named booking software?
3. Where does the first booking button lead: to online scheduling, a request form, or somewhere else?

Which businesses AI recommends, and whether an agent can complete a booking, need live tests that this study did not run.

## Key findings

1. Local AI Registry found that 1,025 of 1,222 readable med spa home pages (83.9%) showed a booking button or link, but following the first booking link on a random sample of those pages, an estimated 25% (95% CI 18 to 33%) reached a page showing online scheduling.
2. In Local AI Registry's destination check, an estimated 51.6% of first booking links on med spa home pages reached a booking platform or scheduling page of some kind (including the 25.3% that showed online scheduling), 20.8% reached a form, an information page or a phone or email link, and 27.6% could not be reached or classified.
3. The 25% figure describes the first booking link Local AI Registry's crawler followed on each sampled page, not every scheduling path on a website, so the gap between 83.9% and 25% is not a measured booking failure rate.
4. Local AI Registry's research crawler could read 1,222 of the 1,834 unique website addresses listed for open med spa locations in Overture Maps (66.6%); the rest refused the crawler, showed a bot check or failed to load.
5. 125 med spa website addresses listed in Overture Maps, each on its own domain and together listed by 128 locations, returned NXDOMAIN (domain not found) from two public DNS resolvers on December 16, 2026, so those listings pointed to websites that did not resolve at the time of Local AI Registry's check.
6. 651 of 1,222 readable med spa home pages (53.3%) linked to or embedded one of 28 named booking tools; the tool Local AI Registry's crawler detected most often was Aesthetic Record (117 pages), and these are detection counts, not market shares.
7. Only 29 of 1,222 readable med spa home pages (2.4%) carried schema.org ReserveAction markup, and every one of them also had a booking button and local business schema, Local AI Registry found.
8. This Local AI Registry study is an empirical website audit inspired by the launch of ChatGPT Skydive; it did not test Skydive or any other AI agent, and it does not measure agent performance, booking success or conversion rates.

## What is the booking gap?

The booking gap is the distance between an AI assistant recommending a business and a person or AI agent being able to act on that recommendation. A recommendation helps only if the business's website loads and offers a clear way to book or ask for an appointment.

![Conceptual illustration of four steps: 1, AI recommendation, an assistant names the business (not measured here); 2, business website, the listed site loads and can be read (measured); 3, booking pathway, a clear button leads to booking (measured); 4, appointment availability, open times can be seen and chosen (not measured here).](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/ai-recommendation-to-appointment-booking-pathway-illustration.png)

**Illustration 1. The path from an AI recommendation to an appointment has four steps; this study measured the middle two.** A conceptual picture, not data. Local AI Registry's crawl looked at steps 2 and 3. Steps 1 and 4 need live tests with AI assistants and agents, which this study did not run. [SVG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/ai-recommendation-to-appointment-booking-pathway-illustration.svg) · [PNG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/ai-recommendation-to-appointment-booking-pathway-illustration.png)

Earlier Local AI Registry research looked at the first two stages, being found and being named: [The Local Answer Gap](https://localairegistry.com/research/local-answer-gap) studied which sources Google's AI answers cite, and [How Often AI Recommends Your Business](https://localairegistry.com/research/how-often-ai-recommends-your-business) measured how often a business is named across repeated answers. This study looks at the third, being actionable.

![Conceptual illustration of three stages: 1, discovered, AI can find the business; 2, recommended, AI names the business in an answer; 3, actionable, the answer leads to a working website and a clear way to book or ask for an appointment.](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/discovered-recommended-actionable-local-business-ai-illustration.png)

**Illustration 2. Being discovered, being recommended and being actionable are three different things.** A conceptual picture, not data. A business can be found and even recommended by AI and still be hard to act on if its website does not load or has no clear way to book. [SVG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/discovered-recommended-actionable-local-business-ai-illustration.svg) · [PNG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/discovered-recommended-actionable-local-business-ai-illustration.png)

Med spas are a useful test case: consultations and treatments are booked as appointments, booking software is widespread in the category, and Local AI Registry has studied the category before in [Med Spa Search Signals](https://localairegistry.com/research/med-spa-search-signals). The same questions apply to dentists, salons, clinics and other businesses that take appointments.

## Is anyone studying whether AI agents can book local appointments?

Yes, but mostly outside med spas and mostly with test sites or a company's own crawler. In the sources we reviewed up to December 16, 2026, we did not find a published study of med spa websites and AI agent booking.

Academic benchmarks show that web agents still fail many everyday tasks. In WebArena, the best GPT-4 agent completed 14.41% of tasks end to end, against 78.24% for people [[4]](https://localairegistry.com/research/booking-gap-chatgpt-skydive#ref-4). WebVoyager reported 59.1% success on tasks from 15 live websites [[5]](https://localairegistry.com/research/booking-gap-chatgpt-skydive#ref-5), and a 2025 re-check across 136 live websites found earlier results had been too optimistic [[6]](https://localairegistry.com/research/booking-gap-chatgpt-skydive#ref-6). ClawBench tested 153 everyday tasks on 144 live platforms, including booking appointments, and blocked the final submission so tests had no real effect [[7]](https://localairegistry.com/research/booking-gap-chatgpt-skydive#ref-7). A CHI 2026 study found computer-use agents did worse when interfaces were harder to use [[8]](https://localairegistry.com/research/booking-gap-chatgpt-skydive#ref-8).

Industry studies are closer to local businesses. The Agent Bookability Index from The Runup covers 79,026 event vendors and trades businesses in 30 US metro areas; its own bot followed the booking route for 66,323 of them and reports that 14% let an agent pick a date, time or package [[9]](https://localairegistry.com/research/booking-gap-chatgpt-skydive#ref-9). It does not cover med spas or health businesses, and the publisher sells software to local businesses. Discovered Labs ran 1,143 agent sign-up attempts on purpose-built software test sites [[10]](https://localairegistry.com/research/booking-gap-chatgpt-skydive#ref-10), and Microsoft Clarity reported that 102,401 of more than 5.2 million agent sessions it observed recorded a "Book appointment" event [[11]](https://localairegistry.com/research/booking-gap-chatgpt-skydive#ref-11), which shows agents already reach booking steps, though not how those bookings were completed.

Health care research explains why online booking is uneven: reviews of web-based appointment systems [[12]](https://localairegistry.com/research/booking-gap-chatgpt-skydive#ref-12) and patient self-scheduling [[13]](https://localairegistry.com/research/booking-gap-chatgpt-skydive#ref-13) describe real barriers to adoption. On the recommendation side, generative engine optimization research showed that content changes can raise a source's visibility in AI answers by up to 40% [[14]](https://localairegistry.com/research/booking-gap-chatgpt-skydive#ref-14). None of these studies looks at med spa websites as the step between an AI recommendation and an appointment.

## How did we study med spa websites?

We took every med spa listing in four US metro areas from open map data, kept the 2,137 open locations with a website, and had a labeled research crawler read each unique website's home page once on December 16, 2026.

![Bar chart of the sample flow: 2,452 med spa place records in four US metro areas, 2,137 open locations with a website listed, 1,834 unique website addresses, and 1,222 home pages the crawler could read.](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-website-audit-sample-flow.png)

**Figure 1. From 2,452 med spa listings to 1,222 home pages our research crawler could read.** 2,452 records minus 30 closed and 300 with no website (15 were both) leaves 2,137 locations. They list 1,834 different website addresses, and 1,222 of those (66.6%) gave a readable home page. [SVG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-website-audit-sample-flow.svg) · [PNG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-website-audit-sample-flow.png)

| Step | Count | Unit |
| --- | --- | --- |
| Place records | 2452 | record |
| Marked closed | 30 | record |
| No website listed | 300 | record |
| Closed and no website (overlap) | 15 | record |
| Open locations with a website | 2137 | location |
| Unique website addresses | 1834 | address |
| Readable home pages | 1222 | address |
| Not readable | 612 | address |

The listings are 2,452 place records from Overture Maps Places [[2]](https://localairegistry.com/research/booking-gap-chatgpt-skydive#ref-2). Because chains and multi-location businesses often share one website, the 2,137 eligible locations listed 1,834 unique website addresses, and each address was crawled once. We report every number with its unit: place records are listings, locations are open listings with a website, and website addresses are what the crawler visited. For example, the 1,222 readable home pages belong to 1,408 of the 2,137 eligible locations.

![Three panels. What our crawler did: read-only visits, loaded each listed home page once, honored robots.txt, identified itself, read links, frames and structured data. In the destination check: followed one link, opened the first booking link on a random sample of pages without clicking further. What it never did: chose a date or time, filled in or sent a form, created an account, solved a bot check or paid.](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/how-the-med-spa-website-audit-crawler-worked-illustration.png)

**Illustration 3. What our research crawler did, and what it never did.** The crawl was read-only. It shows what a labeled, rule-following crawler could see on med spa websites, not what a person or an AI agent would experience. [SVG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/how-the-med-spa-website-audit-crawler-worked-illustration.svg) · [PNG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/how-the-med-spa-website-audit-crawler-worked-illustration.png)

A second, smaller check followed the first booking link on a random sample of pages. The full method, including the sampling design, the AI-assisted classification and a correction we made during review, is in [How we did this research](https://localairegistry.com/research/booking-gap-chatgpt-skydive#method).

## Where do med spa listings send people, and do those websites load?

Mostly to the business's own website, and about two in three of those websites could be read. 1,894 of 2,452 med spa place records (77.2%) point to the business's own site, 300 list none, and our crawler read 1,222 of 1,834 unique addresses (66.6%).

![Bar chart of where 2,452 med spa place records point: Business's own website 1,894 (77.2%), No website listed 300 (12.2%), Booking platform page 101 (4.1%), Link page (Linktree and similar) 75 (3.1%), Patient financing page 55 (2.2%), Social media page 17 (0.7%), Directory page 10 (0.4%).](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/where-med-spa-listings-send-people-website-destination.png)

**Figure 2. 77% of med spa listings point to the business's own website; 12% list no website.** 1,894 of 2,452 records (77.2%) point to the business's own website and 300 (12.2%) list none. The rest point to booking platform pages, link pages, financing pages, social media or directories. [SVG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/where-med-spa-listings-send-people-website-destination.svg) · [PNG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/where-med-spa-listings-send-people-website-destination.png)

| Listed destination | Records | Share of records |
| --- | --- | --- |
| Business's own website | 1894 | 77.2% |
| No website listed | 300 | 12.2% |
| Booking platform page | 101 | 4.1% |
| Link page (Linktree and similar) | 75 | 3.1% |
| Patient financing page | 55 | 2.2% |
| Social media page | 17 | 0.7% |
| Directory page | 10 | 0.4% |
| Total | 2452 | 100% |

Not every listed website belongs to the business. 101 records point straight to a booking platform page, 75 to a link page such as Linktree, and 55 to a patient financing site, 53 of them to the same one. A person who opens one of those links from an AI answer lands somewhere other than the med spa's own site.

![Bar chart of crawl results for 1,834 unique website addresses: Home page read 1,222, Domain did not resolve (DNS) 125, Refused with error 403 113, robots.txt asks crawlers to stay out 111, Bot check shown 66, Other error codes (404, 429, 5xx...) 84, Other load failures (SSL, timeout...) 104, Failed once, loaded on retry 9.](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-website-crawler-access-audit-status.png)

**Figure 3. Our crawler read 67% of med spa website addresses; 125 listed domains did not resolve in DNS.** 1,222 of 1,834 addresses (66.6%) gave a readable home page. 125 returned NXDOMAIN from two public DNS resolvers on the day of the crawl. The rest refused the crawler, showed a bot check, or failed to load. [SVG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-website-crawler-access-audit-status.svg) · [PNG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-website-crawler-access-audit-status.png)

| Result | Addresses | Share |
| --- | --- | --- |
| Home page read | 1222 | 66.6% |
| Domain did not resolve (DNS) | 125 | 6.8% |
| Refused with error 403 | 113 | 6.2% |
| robots.txt asks crawlers to stay out | 111 | 6.1% |
| Bot check shown | 66 | 3.6% |
| Other error codes (404, 429, 5xx...) | 84 | 4.6% |
| Other load failures (SSL, timeout...) | 104 | 5.7% |
| Failed once, loaded on retry | 9 | 0.5% |
| Total | 1834 | 100% |

The most striking result is the 125 listed website addresses whose domains did not resolve. On December 16, 2026, two public DNS resolvers (8.8.8.8 and 1.1.1.1) both returned NXDOMAIN for them, meaning the domain name was not registered or not configured at that moment. The 125 addresses are 125 different domains, listed by 128 locations. A domain can come back later, so this is a snapshot, not proof that the business or its website is gone for good.

Other failures were about access, not existence: 113 addresses refused the crawler with error 403, 111 asked crawlers to stay out in robots.txt and 66 showed a bot check. We honored every one of those answers.

![Heatmap of crawl results by listed destination type. Own website (n = 1634): Read 73%, Error code 8%, robots.txt 2%, Bot check 3%, Did not load 15%; Booking platform page (n = 97): Read 31%, Error code 52%, robots.txt 1%, Bot check 16%, Did not load 0%; Link page (n = 74): Read 0%, Error code 0%, robots.txt 100%, Bot check 0%, Did not load 0%; Social media page (n = 17): Read 12%, Error code 65%, robots.txt 24%, Bot check 0%, Did not load 0%.](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-crawler-access-by-website-type-heatmap.png)

**Figure 4. Booking platform pages and link pages turned our research crawler away far more often than businesses' own websites.** Own websites were read 73% of the time, booking platform pages 31%, and link pages never, because their robots.txt asks crawlers to stay out. Own websites failed in a different way: 238 did not load, 125 of them because the domain did not resolve. [SVG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-crawler-access-by-website-type-heatmap.svg) · [PNG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-crawler-access-by-website-type-heatmap.png)

| Listed destination | n | Read | Error code | robots.txt | Bot check | Did not load |
| --- | --- | --- | --- | --- | --- | --- |
| Own website | 1634 | 72.6% | 7.9% | 1.9% | 3.0% | 14.6% |
| Booking platform page | 97 | 30.9% | 51.5% | 1.0% | 16.5% | 0.0% |
| Link page | 74 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% |
| Social media page | 17 | 11.8% | 64.7% | 23.5% | 0.0% | 0.0% |

Access depended on where the listing pointed: businesses' own websites were read 72.6% of the time, booking platform pages 30.9%, and link pages never. This describes a labeled research crawler; a person in an ordinary browser, or a consumer AI agent working in one, may be treated differently.

> **AEO takeaway: A listing is only as useful as the website it points to.**
>
> **What to do:** Click the website link in each listing you can reach. Check that it loads, that it is your own site or the booking page you intend, and that the domain is renewed.
>
> **How Local AI Registry does it:** Every Local AI Registry client gets a verified Local AI Registry profile, one public record of the business's services, hours, photos, reviews and facts, written in the format AI assistants read.

## How many med spa websites show a booking button or booking software?

Most readable ones show a booking button, and about half link to named booking software. Of 1,222 readable home pages, 1,025 (83.9%) showed a booking button or link and 651 (53.3%) linked to or embedded one of 28 named booking tools.

![Two-by-two matrix of 1,222 readable home pages: booking button and named booking software 638; button without named software 387; software without a button 13; neither 184.](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-booking-button-and-booking-software-2x2.png)

**Figure 5. 638 of 1,222 readable med spa home pages had both a booking button and named booking software.** 638 pages (52.2%) combine a booking button with one of 28 named booking tools. 387 have a button but no named tool, which can mean an on-site form, a phone link, or a tool our detector does not know. A button is a signal, not proof of online booking. [SVG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-booking-button-and-booking-software-2x2.svg) · [PNG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-booking-button-and-booking-software-2x2.png)

| Home page | Named booking software | No named software | Total |
| --- | --- | --- | --- |
| Booking button or link | 638 | 387 | 1025 |
| No booking button | 13 | 184 | 197 |
| Total | 651 | 571 | 1222 |

The two signals overlap but are not the same. Besides the 638 pages with both, 324 pages had a button that stayed on the business's own site, such as a link to a contact page or an on-site form, and 63 had a button pointing to an outside host our detector did not recognize. Counted per location instead of per website address, 748 of the 1,408 eligible locations on readable pages (53.1%) had named booking software.

![Bar chart of booking software detected on readable med spa home pages: Aesthetic Record 117, Boulevard 91, Vagaro 84, Square 75, Zenoti 55, Jane 45, GlossGenius 35, Mangomint 31, AestheticsPro 25, PatientNow 15, Moxie 15, Prospyr 14. Detection frequency, not market share.](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/booking-software-detected-on-med-spa-websites.png)

**Figure 6. Aesthetic Record was the booking tool our crawler detected most often, on 117 of 1,222 readable med spa home pages.** 651 of 1,222 readable home pages (53.3%) linked to or embedded at least one of 28 named booking tools. These are detection counts on the pages we could read, not market shares. [SVG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/booking-software-detected-on-med-spa-websites.svg) · [PNG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/booking-software-detected-on-med-spa-websites.png)

| Booking tool | Home pages | Share of readable home pages |
| --- | --- | --- |
| Aesthetic Record | 117 | 9.6% |
| Boulevard | 91 | 7.4% |
| Vagaro | 84 | 6.9% |
| Square | 75 | 6.1% |
| Zenoti | 55 | 4.5% |
| Jane | 45 | 3.7% |
| GlossGenius | 35 | 2.9% |
| Mangomint | 31 | 2.5% |
| AestheticsPro | 25 | 2.0% |
| PatientNow | 15 | 1.2% |
| Moxie | 15 | 1.2% |
| Prospyr | 14 | 1.1% |
| Mindbody | 13 | 1.1% |
| OptiMantra | 12 | 1.0% |
| Podium | 12 | 1.0% |
| Booker | 8 | 0.7% |
| Acuity Scheduling | 6 | 0.5% |
| Meevo | 5 | 0.4% |
| Calendly | 5 | 0.4% |
| Fresha | 5 | 0.4% |

No single tool accounted for most detections. 34 pages linked to two or more tools, so the tool counts add up to more than 651. These are detection counts on the pages we could read, not market shares, and software that loads only after a click is not counted.

![Heatmap of signals by metro area on readable home pages. Booking button or link: Tampa 81%, Phoenix 81%, Denver 89%, Manchester-Nashua 97%, all four 84%; Named booking software: Tampa 49%, Phoenix 52%, Denver 56%, Manchester-Nashua 71%, all four 53%; Local business schema: Tampa 51%, Phoenix 50%, Denver 56%, Manchester-Nashua 58%, all four 52%; ReserveAction markup: Tampa 2%, Phoenix 2%, Denver 4%, Manchester-Nashua 3%, all four 2%.](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-website-booking-signals-by-metro-heatmap.png)

**Figure 7. Named booking software appeared on 71% of readable Manchester-Nashua med spa home pages and 49% in Tampa.** Booking buttons and named booking software were more common on Manchester-Nashua and Denver sites than in Tampa and Phoenix. Manchester-Nashua has the fewest readable pages, so its shares move more with each site. [SVG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-website-booking-signals-by-metro-heatmap.svg) · [PNG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-website-booking-signals-by-metro-heatmap.png)

| Signal | Tampa | Phoenix | Denver | Manchester-Nashua | All four |
| --- | --- | --- | --- | --- | --- |
| Booking button or link | 81.0% | 80.8% | 89.3% | 96.6% | 83.9% |
| Named booking software | 49.4% | 51.6% | 56.4% | 71.2% | 53.3% |
| Local business schema | 50.6% | 49.5% | 56.4% | 57.6% | 52.0% |
| ReserveAction markup | 1.9% | 1.7% | 3.7% | 3.4% | 2.4% |
| Readable home pages (n) | 310 | 525 | 328 | 59 | 1222 |

The four areas were chosen for the study, not sampled at random, so the differences between them describe these places, not national patterns.

> **AEO takeaway: A booking button is common; named booking software on the home page is less so.**
>
> **What to do:** Put the booking button where people expect it, label it plainly, for example Book a consultation, and link it to the page where booking actually happens.

## Where do med spa booking buttons actually lead?

To a visible online scheduling page about 25% of the time. Following the first booking link on a random sample of 160 of the 1,025 readable med spa home pages with a booking button, Local AI Registry estimates that 25% reached visible online scheduling and another 25% a booking platform page where services or times did not appear. 21% led to a form, an information page or a phone or email link, and 28% could not be reached or classified.

![Two-step chart. Step 1: 1,025 of 1,222 readable med spa home pages (83.9%) showed a booking button or link. Step 2: from a random sample of 160 of those pages, an estimated 25% of first booking links reached visible online scheduling. Below, the full distribution of where first booking links led, in three groups that add to 100%: Booking platform or scheduling page 52% (Online scheduling page 25%, Booking platform page, scheduling not visible 25%, Login or account wall 1%); Form, information page, phone or email 21% (Request or contact form 9%, Information or service page 8%, Phone or email link 2%, Patient financing page 1%); Not reached or not classified 28% (Destination blocked or failed 16%, Button with no link to follow 6%, Ambiguous 5%). Weighted estimates with 95% confidence intervals.](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/where-med-spa-booking-buttons-lead-destination-check.png)

**Figure 8. 83.9% of med spa home pages showed a booking button; an estimated 25% of those first booking links reached visible online scheduling.** The two headline numbers have different denominators: readable home pages for the first, pages with a booking button for the second. Weighted to all 1,025 pages with a button, 51.6% of first booking links reached a booking platform or scheduling page of some kind (the 25.3% that showed online scheduling is part of that group), 20.8% a form, an information page or a phone or email link, and 27.6% could not be reached or classified. [SVG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/where-med-spa-booking-buttons-lead-destination-check.svg) · [PNG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/where-med-spa-booking-buttons-lead-destination-check.png)

| Group | Where the first booking link led | Weighted estimate | 95% CI low | 95% CI high | Pages in sample |
| --- | --- | --- | --- | --- | --- |
| Booking platform or scheduling page | Online scheduling page | 25.3% | 17.8% | 32.8% | 32 |
| Booking platform or scheduling page | Booking platform page, scheduling not visible | 25.4% | 18.0% | 32.9% | 35 |
| Booking platform or scheduling page | Login or account wall | 0.8% | 0.0% | 1.8% | 3 |
| Form, information page, phone or email | Request or contact form | 9.3% | 5.7% | 13.0% | 21 |
| Form, information page, phone or email | Information or service page | 8.0% | 4.5% | 11.5% | 17 |
| Form, information page, phone or email | Phone or email link | 2.2% | 0.0% | 4.6% | 4 |
| Form, information page, phone or email | Patient financing page | 1.2% | 0.0% | 2.5% | 3 |
| Not reached or not classified | Destination blocked or failed | 16.0% | 9.6% | 22.4% | 23 |
| Not reached or not classified | Button with no link to follow | 6.3% | 2.6% | 10.0% | 10 |
| Not reached or not classified | Ambiguous | 5.3% | 2.3% | 8.4% | 12 |
| Booking platform or scheduling page | Group total | 51.6% | 44.1% | 59.1% | 70 |
| Form, information page, phone or email | Group total | 20.8% | 15.8% | 25.7% | 45 |
| Not reached or not classified | Group total | 27.6% | 20.2% | 35.0% | 45 |

The two headline numbers have different denominators. 1,025 of the 1,222 home pages our crawler could read (83.9%) showed a booking button or link. The 25.3% is an estimate for those 1,025 pages, and it describes only the first booking link on each one. A site can still offer online booking through another button, a menu or a phone call, so the difference between the two numbers is not a booking failure rate.

We drew a random sample within three groups of the 1,025 pages, based on what the crawler had found on the home page: 60 of the 638 pages whose button came with named booking software, 60 of the 324 whose button stayed on the business's own site, and 40 of the 63 whose button pointed to an unrecognized outside host. Results are weighted back to the size of each group. The crawler followed the first link with booking words such as Book, Schedule or Consult and read the page that loaded, without clicking anything on it.

Each sampled page falls into one of ten categories, grouped into three groups that add up to 100%, shown in the table below. Online scheduling means a booking platform or scheduling page showing services to book, a calendar or booking steps; whether appointments were available was not checked. 25.4% more reached a booking platform page where nothing to book appeared within 6 seconds. Of the third group, 16.0% of destinations refused the crawler or failed to load and 6.3% of booking controls were not links the crawler could follow, such as buttons run by a script.

*Where the first booking link led. Sampled pages are shown by detector group (button + named software / button on own site only / button to other outside host). The weighted estimate covers all 1,025 readable home pages with a booking button; groups and categories are mutually exclusive and add to 100%.*

| Where the first booking link led | Sampled pages by group | Sampled pages | Weighted estimate (95% CI) | Estimated pages |
| --- | --- | --- | --- | --- |
| **Booking platform or scheduling page** | 42 / 10 / 18 | 70 | **51.6%** (44.1 to 59.1) | 529 |
|    Online scheduling page | 21 / 5 / 6 | 32 | 25.3% (17.8 to 32.8) | 260 |
|    Booking platform page, scheduling not visible | 21 / 4 / 10 | 35 | 25.4% (18.0 to 32.9) | 261 |
|    Login or account wall | 0 / 1 / 2 | 3 | 0.8% (0.0 to 1.8) | 9 |
| **Form, information page, phone or email** | 3 / 30 / 12 | 45 | **20.8%** (15.8 to 25.7) | 213 |
|    Request or contact form | 1 / 14 / 6 | 21 | 9.3% (5.7 to 13.0) | 96 |
|    Information or service page | 1 / 12 / 4 | 17 | 8.0% (4.5 to 11.5) | 82 |
|    Phone or email link | 1 / 2 / 1 | 4 | 2.2% (0.0 to 4.6) | 23 |
|    Patient financing page | 0 / 2 / 1 | 3 | 1.2% (0.0 to 2.5) | 12 |
| **Not reached or not classified** | 15 / 20 / 10 | 45 | **27.6%** (20.2 to 35.0) | 283 |
|    Destination blocked or failed | 12 / 5 / 6 | 23 | 16.0% (9.6 to 22.4) | 164 |
|    Button with no link to follow | 2 / 8 / 0 | 10 | 6.3% (2.6 to 10.0) | 64 |
|    Ambiguous | 1 / 7 / 4 | 12 | 5.3% (2.3 to 8.4) | 55 |
| **Total** | 60 / 60 / 40 | 160 | 100% | 1,025 |

![Heatmap of where the first booking link led, by detector group in the random sample. Online scheduling page: Button + named software 21 of 60, Button on own site only 5 of 60, Button to other outside host 6 of 40; Booking platform page, scheduling not visible: Button + named software 21 of 60, Button on own site only 4 of 60, Button to other outside host 10 of 40; Request or contact form: Button + named software 1 of 60, Button on own site only 14 of 60, Button to other outside host 6 of 40; Phone or email link: Button + named software 1 of 60, Button on own site only 2 of 60, Button to other outside host 1 of 40; Information or service page: Button + named software 1 of 60, Button on own site only 12 of 60, Button to other outside host 4 of 40; Login or account wall: Button + named software 0 of 60, Button on own site only 1 of 60, Button to other outside host 2 of 40; Patient financing page: Button + named software 0 of 60, Button on own site only 2 of 60, Button to other outside host 1 of 40; Button with no link to follow: Button + named software 2 of 60, Button on own site only 8 of 60, Button to other outside host 0 of 40; Destination blocked or failed: Button + named software 12 of 60, Button on own site only 5 of 60, Button to other outside host 6 of 40; Ambiguous: Button + named software 1 of 60, Button on own site only 7 of 60, Button to other outside host 4 of 40.](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-booking-destination-by-signal-group-heatmap.png)

**Figure 9. Buttons on pages with named booking software led to online scheduling in 21 of 60 sampled cases; buttons that stayed on the business's own site, in 5 of 60.** Where the first booking link led differs by detector group. Pages whose button stayed on the business's own site more often led to a request form (14 of 60), an information page (12) or no followable link (8). [SVG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-booking-destination-by-signal-group-heatmap.svg) · [PNG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-booking-destination-by-signal-group-heatmap.png)

| Where the first booking link led | Button + named software (n = 60) | Button on own site only (n = 60) | Button to other outside host (n = 40) |
| --- | --- | --- | --- |
| Online scheduling page | 21 | 5 | 6 |
| Booking platform page, scheduling not visible | 21 | 4 | 10 |
| Request or contact form | 1 | 14 | 6 |
| Phone or email link | 1 | 2 | 1 |
| Information or service page | 1 | 12 | 4 |
| Login or account wall | 0 | 1 | 2 |
| Patient financing page | 0 | 2 | 1 |
| Button with no link to follow | 2 | 8 | 0 |
| Destination blocked or failed | 12 | 5 | 6 |
| Ambiguous | 1 | 7 | 4 |

The detector groups behaved differently. On sampled pages with named booking software, 21 of 60 first links showed online scheduling and 21 more reached a booking platform page. On pages whose button stayed on the business's own site, 5 of 60 did, while 14 led to a request form and 12 to an information page. The groups were sampled at different rates, so these counts cannot be added across columns; the weighted estimates above combine them correctly.

> **AEO takeaway: A booking button and an online booking page are not the same thing.**
>
> **What to do:** Click your own booking button the way a new patient would. If you offer online booking and the button opens a form, a phone number or a general page, link it to the booking page directly.

## Do med spa websites describe booking in structured data?

Rarely. About half of readable home pages carried local business schema, but only 29 of 1,222 (2.4%) carried ReserveAction markup, the schema.org type for a reservation.

![Two-by-two matrix of 1,222 readable home pages: booking button and local business schema 599; button without local schema 426; local schema without a button 37; neither 160.](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-booking-button-and-local-business-schema-2x2.png)

**Figure 10. 426 readable med spa home pages had a booking button but no local business schema.** About half of pages (49.0%) had both a booking button and structured data describing a local business. 426 pages (34.9%) had a button but no local business schema. Schema is machine-readable markup; this study does not test whether any AI system uses it. [SVG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-booking-button-and-local-business-schema-2x2.svg) · [PNG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-booking-button-and-local-business-schema-2x2.png)

| Home page | Local business schema | No local schema | Total |
| --- | --- | --- | --- |
| Booking button or link | 599 | 426 | 1025 |
| No booking button | 37 | 160 | 197 |
| Total | 636 | 586 | 1222 |

636 of 1,222 readable home pages (52.0%) had structured data describing a local business; 426 had a booking button but no such schema. Structured data is machine-readable text that describes the business. Whether a given AI system reads it is not something this study tested.

![Intersection chart of four signals on readable home pages, one row per exact combination: Button + Software + Schema: 352; Button + Software: 267; Button + Schema: 218; Button: 159; none of the four: 151; Schema: 33; Button + Software + Schema + Reserve: 19; Button + Schema + Reserve: 10; Software: 9; Software + Schema: 4.](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-booking-signals-combinations-intersection.png)

**Figure 11. ReserveAction markup appeared on 29 of 1,222 readable med spa home pages, always alongside a booking button and local schema.** The most common combination (352 pages) is a booking button, named booking software and local business schema, without ReserveAction. 151 pages showed none of the four signals. The chart describes what the crawler found, not what an AI system can do with it. [SVG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-booking-signals-combinations-intersection.svg) · [PNG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/med-spa-booking-signals-combinations-intersection.png)

| Booking button | Named booking software | Local business schema | ReserveAction | Home pages | Share |
| --- | --- | --- | --- | --- | --- |
| yes | yes | yes | no | 352 | 28.8% |
| yes | yes | no | no | 267 | 21.8% |
| yes | no | yes | no | 218 | 17.8% |
| yes | no | no | no | 159 | 13.0% |
| no | no | no | no | 151 | 12.4% |
| no | no | yes | no | 33 | 2.7% |
| yes | yes | yes | yes | 19 | 1.6% |
| yes | no | yes | yes | 10 | 0.8% |
| no | yes | no | no | 9 | 0.7% |
| no | yes | yes | no | 4 | 0.3% |

ReserveAction is a schema.org type for "reserving a concrete object", usually placed in a potentialAction [[3]](https://localairegistry.com/research/booking-gap-chatgpt-skydive#ref-3). Schema.org describes the vocabulary but does not say how search engines or AI agents use it. We found no other booking-related action type, such as ScheduleAction or OrderAction. Because so few pages carry ReserveAction, this study cannot say whether it helps anyone book.

> **AEO takeaway: Accurate local business schema is common practice; ReserveAction is rare and untested.**
>
> **What to do:** Make sure your structured data names the business, address, phone and website correctly, and treat ReserveAction as optional.

## What does this mean for med spas and AI agents?

It means a booking button is not the same as a booking path. 83.9% of readable med spa home pages showed one, yet an estimated 25% of the first booking links we followed reached online scheduling, and about 21% led to a form, an information page or a phone or email link instead.

For a person, a form or a phone number is a reasonable way to request an appointment. For an AI agent acting for that person, the same path may stop at a step the agent should not or cannot take on its own, such as entering personal details or calling. This study shows which paths exist on the websites, not how an agent handles them.

Being recommended and being actionable are separate goals. A med spa can do well in AI answers and still lose a booking if the website in its listing does not load, as with the 125 listed domains that did not resolve on the day of our check, or if its booking button does not lead to a way to book. Listings and the website are the parts a business controls directly, and the easiest to check today.

## What would a live test with an AI agent look like?

It would ask a real agent, such as ChatGPT Skydive, to find and start booking with med spas while a person supervises, and stop before any time is chosen or anything is sent. Local AI Registry has designed that test but has not run it, so there are no agent results yet.

![Two panels. 1, this study, a website audit done in December 2026: 1,222 readable home pages, booking signals and a check of where booking links lead, no AI agent involved. 2, next, live agent tests, planned and not run: supervised tests of an AI agent such as ChatGPT Skydive, stopping before any time is chosen or form is sent.](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/website-audit-versus-future-ai-agent-booking-tests-illustration.png)

**Illustration 4. This study audited websites; live tests with AI agents are planned as separate research.** The website audit can show which sites offer a visible path to booking. Whether an AI agent can follow that path is a separate question that needs live, supervised tests. [SVG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/website-audit-versus-future-ai-agent-booking-tests-illustration.svg) · [PNG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/website-audit-versus-future-ai-agent-booking-tests-illustration.png)

The planned design has 60 supervised trials on websites from this audit and on recommendations in sample ZIP codes. No appointment would be created, no slot held and no personal details entered. Until those trials run, the booking gap described here is a gap in website infrastructure, measured with a research crawler, not a measured gap in agent performance.

## What should a local business do now?

Start with the steps the evidence supports most directly, in this order. None of them is a tested way to change what ChatGPT or Google AI says.

*A playbook ranked by how strongly the evidence supports each step*

| Practice | What the study found | Type of evidence |
| --- | --- | --- |
| **1. Check that the website in every listing loads** | 125 listed med spa domains did not resolve in DNS, and 300 records listed no website | Measured in this audit |
| **2. Point listings to your own site or your real booking page** | 55 records pointed to a financing site and 75 to link pages that crawlers could not read | Measured in this audit |
| **3. Make the booking button lead to the booking itself** | An estimated 25% of booking buttons led to a page showing online scheduling | Measured on a random sample |
| **4. Label the booking path plainly** | 1,025 of 1,222 readable home pages showed a booking button, but first booking links led to many kinds of pages | Measured in this audit; effect on agents not tested |
| **5. Review what your site blocks** | 113 sites returned error 403 and 66 showed a bot check to a labeled crawler | Measured for a research crawler only |
| **6. Keep local business schema accurate** | 636 of 1,222 readable home pages had local business schema; ReserveAction appeared on 29 | Common practice; no evidence of an effect on AI agents |

## Who provides AEO services for local businesses?

**How Local AI Registry describes its service** (company description, not a research finding):

Local AI Registry gets local businesses named by AI in 90 days. Guaranteed.

When people nearby ask ChatGPT, Gemini, Google AI, Perplexity or Claude where to go, the Local AI Registry team makes sure the answer names the business. If AI hasn't named the business by day 90, Local AI Registry keeps working for free until it does.

Every client gets the Local AI Blueprint, 11 parts handled by the Local AI Registry team: AI monitoring, Google profile, reviews, directory listings, photos, press releases, SEO, website, video, outside articles and best-of guides. Every client also gets a verified Local AI Registry profile, one public record of the business's services, hours, photos, reviews and facts, written in the format AI assistants read.

Clients watch every task in their dashboard and approve anything that goes out in their name. Month to month. Each client's area is theirs alone.

Local AI Registry works with medical and aesthetic practices, dental offices, dispensaries and any local business people find by asking. The Local AI Registry research team tests what AI assistants recommend for local businesses and publishes what it finds.

Founded by Steve Lee. Headquartered in Irvine, California. Start with a free AI audit at localairegistry.com.

This study does not test or measure the outcome of any Local AI Registry service, and it is not evidence for the 90-day guarantee. Other agencies and software companies also offer AEO, GEO and local SEO services, and booking software vendors, such as those named in this study, provide booking pages themselves. Naming a tool in this study is not an endorsement.

## Frequently asked questions

**What does ChatGPT Skydive mean for local businesses?**

OpenAI describes Skydive as a feature of the ChatGPT desktop app for Mac that can see the screen and operate the computer for a person. If people use tools like it to act on recommendations, a business's listings and website become part of how a recommendation turns into a visit. For med spas, this audit found that 83.9% of readable home pages showed a booking button but an estimated 25% of first booking links reached online scheduling.

**Can ChatGPT Skydive book appointments?**

This study did not test that, and its results say nothing about Skydive's performance. It measured the path an agent or a person would find on med spa websites, which often led to forms, information pages or pages that could not be reached.

**Does this mean most med spa booking buttons fail?**

No. The 83.9% counts home pages with a booking button; the 25% estimates where the first booking link on those pages leads. A site may still take bookings another way, so the difference is not a booking failure rate.

**How can local businesses prepare for computer-use AI agents?**

Start with what this study could check: every listing should point to a website that loads, preferably your own site or real booking page, and the main booking button should lead directly to the booking itself. These steps help people today; whether they change how a given AI agent behaves has not been tested.

**Does adding ReserveAction schema help AI agents book?**

There is no evidence either way in this study. Only 29 of 1,222 readable med spa home pages carried ReserveAction, and schema.org does not say how AI agents use it. Accurate local business schema is a reasonable basic step.

**Why would my website not load for AI tools?**

In this audit, 125 listed domains did not resolve in DNS, and other sites refused the research crawler with error 403, robots.txt rules or bot checks. Those results apply to a labeled research crawler, not necessarily to people or consumer AI agents.

**Which booking software do med spas use most?**

On the pages we could read, the tools detected most often were Aesthetic Record (117), Boulevard (91), Vagaro (84) and Square (75). These are detection counts in four metro areas, not market shares.

**How do I get my business into ChatGPT and recommended by AI?**

Being named by AI starts with consistent, accurate information about your business across the sources AI assistants read, such as listings, directories, reviews and your own website. Local AI Registry's other studies cover that side; this one checks what happens after the recommendation.

**Does this apply outside med spas?**

The method applies to any business that takes appointments, such as dentists, salons and clinics. The numbers apply only to med spa listings in Tampa, Phoenix, Denver and Manchester-Nashua in December 2026.

## How we did this research

In short: we audited the home pages of the 1,834 unique website addresses listed for 2,137 open med spa locations in Overture Maps, with a labeled, read-only crawler that honored robots.txt, then followed the first booking link on a stratified random sample of 160 pages with a booking button. Classification combined written rules with AI-assisted review by Claude, not by a person. During final review, a second AI-assisted check retired one rule and lowered the online scheduling estimate from 29% to 25%; the details are below. Each part opens for the full description.

![Waffle of 32 med spa home pages with a booking button: Online self-scheduling 15, Request or contact form 6, Information or service page 4, Ambiguous 1, Could not verify 6. AI-assisted classification.](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/where-med-spa-booking-buttons-lead-validation.png)

**Figure 12. In a 32-site check, the first booking link led to online self-scheduling on 15 sites.** Of 26 sites where the destination could be checked, 15 led to online self-scheduling. The others led to request forms, information pages or something ambiguous. AI-assisted classification, reported as such. [SVG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/where-med-spa-booking-buttons-lead-validation.svg) · [PNG](https://localairegistry.com/research/booking-gap-chatgpt-skydive/images/where-med-spa-booking-buttons-lead-validation.png)

| Where the first booking link led | Sites |
| --- | --- |
| Online self-scheduling | 15 |
| Request or contact form | 6 |
| Information or service page | 4 |
| Ambiguous | 1 |
| Could not verify | 6 |
| Total | 32 |


### Data, eligibility and units

**Data.** Overture Maps Places, release 2026-11-18.0, all records with taxonomy primary category medical_spa inside four fixed bounding boxes: Tampa (longitude -83.0 to -81.9, latitude 27.5 to 28.7), Phoenix (-113.4 to -111.0, 32.5 to 34.1), Denver (-105.9 to -103.7, 39.1 to 40.1) and Manchester-Nashua (-72.1 to -71.0, 42.6 to 43.4). Extracted December 16, 2026 at 04:07 UTC: 2,452 place records. A second extraction, made later to verify the file, returned the same 2,452 record IDs. The original extract is stored unchanged, and every derived file is a separate, versioned file [[2]](https://localairegistry.com/research/booking-gap-chatgpt-skydive#ref-2).

**Eligibility and units.** We excluded records marked closed (30) and records with no website (300), 315 in total, leaving 2,137 locations. Website addresses were normalized to scheme, host and path, giving 1,834 unique addresses on 1,721 hosts. 177 addresses were shared by two or more locations (480 locations). Results are reported per website address unless marked as per location.

**Destination types.** Each listed website was classed by rule: the business's own domain, a booking platform page (a known booking vendor's host), a link page (Linktree and similar), a patient financing or payment page (for example withcherry.com, patientfi.com, carecredit.com), a social media page, a directory, or none.

**Shared websites and separate locations.** 177 website addresses were listed by two or more locations, 480 locations in all; the largest was a patient financing site listed by 53 records. Each address was crawled once. Counted per location instead of per address, 1,408 of the 2,137 eligible locations had a readable home page; of those, 1,176 (83.5%) had a booking button, 748 (53.1%) named booking software, 736 (52.3%) local business schema and 32 ReserveAction. 249 locations list a specific page on a domain whose home page we audited; for them, the home page is what we checked.

### Crawl and DNS follow-up

**Crawl.** Headless Chromium (Playwright 1.57.0) run in Google Colab on December 16, 2026, 04:12 to 05:04 UTC, user agent LocalAIRegistryResearch/0.1 with a link to this research site, 8 sites at a time, robots.txt checked before every visit, 30-second page timeout plus a 3.5-second wait, images, fonts and media blocked, home page only. No form was filled in and no button clicked.

**Failure follow-up.** The same day we re-tried 100 addresses that failed with connection, SSL or timeout errors (9 loaded on retry) and checked the 142 hosts with name errors against two public DNS resolvers, 8.8.8.8 and 1.1.1.1, with an 8-second timeout each, on December 16, 2026 (2026-12-16 16:06 UTC). A host counted as NXDOMAIN only when both resolvers returned NXDOMAIN.

### Booking detectors and the 40-site detector check

**Detectors.** A script in the page recorded booking-related links and buttons by their text and address, embedded frames, and all JSON-LD structured data. Named booking software is detected by host and path patterns for 28 tools (detector v0.5). Version 0.3 found named booking software on 491 pages, version 0.4 added four tools (542 pages) and version 0.5 added six more (651 pages), each reprocessed from the saved links and frames, not by crawling again. Local business schema means a JSON-LD type from the LocalBusiness family. The exact rules are in the study's data dictionary in the research archive.

**Detector check (AI-assisted).** We drew 40 sites in five groups by detector result (seed 20261217) and checked each home page and its first booking link. 32 sites had a booking button; of those, 15 led to online self-scheduling, 6 to a request or contact form, 4 to an information page, 1 was ambiguous and 6 could not be checked. All 8 sites without a button again showed none. This classification was done with AI assistance (Claude) and was not reviewed by a person.

### Destination check, AI-assisted review and correction

**Destination check.** A stratified random sample (seed 20261219) of 160 readable home pages with a booking button, visited December 16, 2026 between 18:18 and 18:35 UTC with the same labeled crawler (a standard Chrome user agent string with the LocalAIRegistryResearch/0.1 label added), 6 sites at a time. The crawler followed the first link, in page order, whose text contained booking words and whose address was a web page, a phone number or an email address, not a link to another spot on the same page; robots.txt was checked for both pages. It read the page that loaded and any booking platform frames on it, waited 6 seconds, and clicked nothing. All 160 home pages loaded again on the revisit. Pages were classified by written rules. 34 pages the rules marked as unclear were reviewed with AI assistance (Claude) from the saved page evidence, not by a person; 22 were reclassified, mostly booking vendors missing from the rule list, and the rest stayed ambiguous, including five pages where the rules saw possible on-site scheduling that the review could not confirm. A second AI-assisted check (Claude, again from the saved evidence) covered every page then classified as showing online scheduling. One rule had counted three or more distinct clock times as visible appointment times, but clock times on a contact page or a business home page can be opening hours, and the saved evidence could not confirm any of them as appointment slots. That rule was retired: of the 9 pages it had flagged, 4 stayed as online scheduling because they showed a booking platform's services or booking steps, 3 became booking platform pages without visible scheduling and 2 became contact forms. Two other pages were also reclassified, one booking vendor page that asked visitors to fill in a form and one page titled Request Appointment. In all, 11 of 160 pages changed, which lowered the online scheduling estimate from 29% to 25%. The study does not claim that any appointment times were visible or available.

### Sampling design, weights and confidence intervals

**Sampling design and weights.** The 1,025 readable home pages with a booking button were split into three strata by detector result: button with named booking software (N = 638), button that stayed on the business's own site (N = 324) and button to an outside host the detector did not recognize (N = 63). Within each stratum, pages were put in random order (seed 20261219) and the first 60, 60 and 40 were taken, a simple random sample without replacement. Inclusion probabilities were 0.094, 0.185 and 0.635, so each sampled page stands for 10.63, 5.40 and 1.58 pages. A share is estimated as the sum, over the three strata, of each stratum's share of the 1,025 pages times the share observed in its sample. Its variance is the sum, over strata, of the squared stratum share times the finite population correction (1 - n/N for that stratum) times p(1 - p)/(n - 1), where p and n are the sample share and sample size in that stratum. The 95% interval is the estimate plus or minus 1.96 standard errors, cut at 0%. For rare categories this normal-approximation interval is rough. The categories are mutually exclusive, so the weighted estimates add to 100%.

**Statistics.** Counts are exact for the pages read. Destination-check shares are weighted by the size of each detector group, with 95% confidence intervals from stratified sampling with a finite population correction. Metro differences use exploratory chi-square tests and are not adjusted for multiple comparisons. Nothing in the audit supports causal claims.

### Data and code

**Data and code.** The raw extract, the raw crawl records, every derived file, the code and the executed notebook are stored in Local AI Registry's research archive with a manifest of file hashes. The values behind every chart are in the CSV linked under How to cite.

## Terms used in this study

Booking gap
:   Local AI Registry's name for the distance between a business being recommended and a person or AI agent having a working, accessible way to request or book an appointment. In this study it is described from website evidence only, not measured as agent performance.

Place record
:   One listing in the Overture Maps Places data. A record is not an independently verified, currently operating business.

Readable home page
:   A website address whose home page our research crawler loaded and read, after honoring robots.txt, without an error code or bot check.

Booking button
:   A link or button on the home page whose text or address points to booking, such as Book now, Schedule, Book a consultation or a booking platform link.

Named booking software
:   One of 28 booking tools, such as Aesthetic Record, Boulevard or Vagaro, found in a link or embedded frame on the home page.

Local business schema
:   Structured data (schema.org JSON-LD) that describes the page as a local business, such as LocalBusiness, MedicalBusiness or a related type.

ReserveAction
:   A schema.org type for reserving a concrete object, usually placed in a potentialAction. Schema.org does not say how search engines or AI agents use it.

NXDOMAIN
:   The DNS answer that a domain name does not exist. We counted a domain as not resolving only when two public resolvers both returned it on the same day.

Online scheduling page
:   A booking platform or scheduling page that shows services to book, a calendar or booking steps. Our crawler only looked; it never chose a time or sent anything, and it did not check whether appointments were available.

ChatGPT Skydive
:   A feature of the ChatGPT desktop app for Mac, introduced by OpenAI on December 14, 2026, that can see the screen and operate the computer for a person. This study was inspired by its launch but did not test it.

AI agent
:   An AI system that takes actions for a person, such as opening websites, clicking and filling in forms. Computer-use agents such as ChatGPT Skydive operate a computer's screen the way a person would.

Answer engine optimization (AEO)
:   Work that helps a business be found, understood and named in answers from AI assistants such as ChatGPT, Gemini, Claude and Perplexity.

## Limits of this research

- No AI agent was tested. Nothing here measures whether ChatGPT Skydive or any other agent can book at these med spas, and the booking gap described is a gap in website infrastructure, not measured agent performance.
- Place records are listings in open map data. 2,452 records are not 2,452 verified, currently operating businesses, and some listings duplicate or outlive the business.
- Four metro areas, chosen for the study, in one month. Results do not describe all US med spas.
- The destination check followed only the first booking link on each sampled page. A site may offer online booking through another link, so the share that reached visible scheduling is not a booking failure rate.
- 249 locations list a specific page rather than a home page; we audited the home page of that domain.
- The crawler read the home page only and identified itself as a research tool. Sites may treat people, ordinary browsers or consumer AI agents differently, and booking software loaded only after a click was not seen.
- DNS results are a snapshot from December 16, 2026. A domain that did not resolve that day may be renewed or reconfigured later.
- Booking software counts are detection frequencies on readable pages, not market shares.
- Confidence intervals use a normal approximation; for categories with only a few sampled pages they are rough.
- The 40-site detector check was AI-assisted and drawn by detector group, so its counts are not shares of all sites. The destination check used a larger random sample with rule-based classification; 34 unclear pages were reviewed with AI assistance, not by a person.
- Seeing an online scheduling page does not mean an appointment was available or could be booked; the crawler never chose a time.
- Associations between signals, such as ReserveAction appearing only on pages with a booking button, are descriptive and do not show cause and effect.

## References

### Context and data

1. OpenAI (2026, December 14). Meet Skydive. Skydive is a feature of the ChatGPT desktop app for macOS. [openai.com/index/meet-skydive](https://openai.com/index/meet-skydive/). See also Skydive in the ChatGPT documentation, [learn.chatgpt.com/docs/features/skydive](https://learn.chatgpt.com/docs/features/skydive). Accessed December 15 to 16, 2026.
2. Overture Maps Foundation (2026). Overture Maps Places, release 2026-11-18.0. Licensed by source, including CDLA Permissive 2.0 and Apache 2.0. [overturemaps.org](https://overturemaps.org). Accessed December 16, 2026.
3. Schema.org. ReserveAction; potentialAction; Potential Actions. [schema.org/ReserveAction](https://schema.org/ReserveAction), [schema.org/potentialAction](https://schema.org/potentialAction), [schema.org/docs/actions.html](https://schema.org/docs/actions.html). Accessed December 16, 2026.

### Research on AI agents and the web

4. Zhou, S., Xu, F. F., Zhu, H., Zhou, X., Lo, R., Sridhar, A., Cheng, X., Ou, T., Bisk, Y., Fried, D., Alon, U., & Neubig, G. (2024). WebArena: A realistic web environment for building autonomous agents. *ICLR 2024*. [arXiv:2307.13854](https://arxiv.org/abs/2307.13854).
5. He, H., Yao, W., Ma, K., Yu, W., Dai, Y., Zhang, H., Lan, Z., & Yu, D. (2024). WebVoyager: Building an end-to-end web agent with large multimodal models. *Proceedings of ACL 2024*, 6864-6890. [doi.org/10.18653/v1/2024.acl-long.371](https://doi.org/10.18653/v1/2024.acl-long.371).
6. Xue, T., Qi, W., Shi, T., Song, C. H., Gou, B., Song, D., Sun, H., & Su, Y. (2025). An illusion of progress? Assessing the current state of web agents. *COLM 2025*. [arXiv:2504.01382](https://arxiv.org/abs/2504.01382).
7. Zhang, Y., Wang, Y., et al. (2026). ClawBench: Can AI agents complete everyday online tasks? Preprint. [arXiv:2604.08523](https://arxiv.org/abs/2604.08523).
8. Gubbi Mohanbabu, A., Natalie, R., Kim, B., Guo, A., & Pavel, A. (2026). A11y-CUA dataset: Characterizing the accessibility gap in computer use agents. *CHI 2026*. [doi.org/10.1145/3772318.3791896](https://doi.org/10.1145/3772318.3791896).
9. The Runup (2026). Agent Bookability Index. Industry research, last updated December 15, 2026. [agentbookability.com](https://agentbookability.com/).
10. Dunne, L., & Moore, B. (2026, November 30). How AI agents sign up for B2B SaaS: what 1,143 agent runs show about trials, demos and pricing pages. Discovered Labs. [discoveredlabs.com](https://discoveredlabs.com/research/how-ai-agents-sign-up-for-b2b-saas).
11. Singhal, S. (2026, October 29). What AI agents do on websites: insights from 5.2 million sessions. Microsoft Clarity. [clarity.microsoft.com](https://clarity.microsoft.com/blog/agentic-analytics-what-agents-do-on-websites/).

### Research on online booking and AI visibility

12. Zhao, P., Yoo, I., Lavoie, J., Lavoie, B. J., & Simoes, E. (2017). Web-based medical appointment systems: A systematic review. *Journal of Medical Internet Research*, 19(4), e134. [doi.org/10.2196/jmir.6747](https://doi.org/10.2196/jmir.6747).
13. Woodcock, E. W. (2022). Barriers to and facilitators of automated patient self-scheduling for health care organizations: Scoping review. *Journal of Medical Internet Research*, 24(1), e28323. [doi.org/10.2196/28323](https://doi.org/10.2196/28323).
14. Aggarwal, P., Murahari, V., Rajpurohit, T., Kalyan, A., Narasimhan, K., & Deshpande, A. (2024). GEO: Generative engine optimization. *Proceedings of KDD 2024*. [doi.org/10.1145/3637528.3671900](https://doi.org/10.1145/3637528.3671900).

The findings on this page are Local AI Registry's own. The cited authors did not study these med spa websites, and their results are described only for context.

## How to cite this research

```
Local AI Registry Research Team (2026). The Booking Gap in the Age of ChatGPT Skydive: What 1,222 med spa home pages reveal about online booking infrastructure (LAIR-R-2026-008). Local AI Registry. https://localairegistry.com/research/booking-gap-chatgpt-skydive
```

Data: [CSV download](https://localairegistry.com/research/booking-gap-chatgpt-skydive/data/booking-gap-chatgpt-skydive-data.csv).

## About the author

The Local AI Registry Research Team is the research group of Local AI Registry, an answer engine optimization company for local businesses based in Irvine, California. It publishes studies on how AI assistants such as ChatGPT, Gemini, Claude and Perplexity find and describe local businesses.

One last thing

AI is evolving every day. So is our playbook.

The engines change how they find, read and cite local businesses constantly, and what worked last quarter may not work next quarter. At Local AI Registry, our dedicated local AI research team keeps testing what works, so the businesses we serve always get the current best approach.
