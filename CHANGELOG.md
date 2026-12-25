# Changelog

What a reader of the published versions should know. The full comparison of version 0 with version 0.1 is in [CORRECTIONS_v0_to_v0.1.md](CORRECTIONS_v0_to_v0.1.md). Files on Zenodo are not changed afterwards; a correction comes with the next version. The numbers C-01 and so on are those of the project's full list; the data files refer to some of them, so the gaps stay.

## Known errors and open points in versions 0.1 and 0.1.1

- **Eight organisations, not ten.** The limits section of both papers says twelve claims from ten organisations. `claims_v0.1.csv` holds twelve claims from eight: Amazon, Anthropic, Google, Meta, Microsoft, OpenAI, Salesforce and Snap.
- **The date of the Anthropic Institute's piece is not confirmed.** The scorecard says 4 June 2026, from press reports. The saved page gives no date; its "As of May 2026" belongs to the figure, not to the piece.
- **Three sources support no row.** `source_register.csv` lists AIRA2 (arXiv 2603.26499), ResearchGym (arXiv 2602.15112) and the suite of arXiv 2606.07462,  which no claim or trigger cites.
- **One address leads to the wrong place.** For the Salesforce interview the register gives `bloomberg.com`. The transcript came from the posted video, whose address the row does not name.

## Corrections to version 0

- **C-01.** Greg Brockman of OpenAI made his claim on 20 April 2026, not in January 2026.
- **C-02.** Version 0 said that no claim states what its percentage is of. The Anthropic Institute's piece did, and it was public before the deposit.
- **C-03.** Version 0 said that no claim isolates the research loop. OpenAI's post of 5 February 2026 did.
- **C-08.** Both had been missed because version 0 did not search the time before its deposit for claims it did not hold yet.
- **C-10.** The scale of `motive_tier` was turned round: 1 is now the least incentive, 5 the strongest. Turn a tier of version 0 round before you compare. For `sequoia_brockman_ascent` the tier describes the claim, not the event page that gives its date.
- **C-13.** OpenAI's figure is about the code of the listeners, not OpenAI's own, and the speaker hedged it. The talk gives no figure for OpenAI's own code.
- **C-17.** Google's figure comes from Sundar Pichai's post of 22 April 2026, not from the earnings call for the first quarter of 2025.

## Notes that the data files refer to

- **C-09.** The Anthropic Institute's piece states its factor of eight in two ways: per day against 2024, and per quarter against 2021 to 2025. These cannot be one measurement, and the piece does not say which counts. The graded claim is the share of merged code, so no score changes.
- **C-14.** Anthropic gave three levels within about six weeks: "most" of its code and no manually written code anywhere at the company, both in one talk on 20 April 2026, and more than 80% of merged code in the later piece. They do not count as sources for one another.
- **C-16.** Salesforce's figure changes its meaning during the interview. Marc Benioff first speaks of productivity of 30 to 50%. The interviewer turns this into AI doing 30 to 50% of the work, and he takes it over.
- **C-19.** One recording supports two rows. Microsoft's 20 to 30% covers some of its projects, not all repositories, and its acceptance rate is another measure. Meta's figure is a target, not a measurement. Whether it means the development of Llama or all development can be read both ways; the row counts as research loop, and the claims file keeps both readings.
