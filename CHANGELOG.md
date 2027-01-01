# Changelog

What a reader of the published versions should know. The full comparison of version 0 with version 0.1 is in [CORRECTIONS_v0_to_v0.1.md](CORRECTIONS_v0_to_v0.1.md). Published files are not changed afterwards; a correction comes with the next version. Where the parts below differ, the part on version 0.2 holds.

## 1 January 2027

- The README now starts with a Summary and links to `docs/DETAILS.md` for the full file table, older version files and unprinted v0.1.1 correction notes (no paper or data file changed).

## Version 0.2, 26 December 2026

The files of version 0.2 carry their own names. The files of versions 0 and 0.1 stay here as history.

**What is new**

- **The claims.** Version 0.1.1 marked 12 claims made between August 2024 and August 2026. Version 0.2 marks 58 claims that 27 companies made between 24 December 2025 and 24 December 2026. They were chosen by a rule that was written before the search (`ENTRY_RULE.md`): for each company the newest statement on its share of code, on its share of other work and on output or speed.
- **The search.** 38 companies, 330 transcripts of calls and stage talks, and 132 letters, slides and transcripts from the companies' investor pages.
- **The first test.** "Denominator defined" is called "base defined" now, and its rule is written out. The other three tests are the same.
- **Two new tables.** `changes_v0.2.csv` holds eight companies that gave AI's share of their code for two dates. `facts_v0.2.csv` holds the words behind every other statement of the paper.
- **The register of red lines, events and dates is gone.** Its red lines stand in `red_lines_v0.2.csv`, with those of Google DeepMind, and its dated forecasts in `forecasts_v0.2.csv`, each with its outcome.
- **The columns** for the motive of a speaker and for the kind of measurement are gone. A new column says whether the company has published its method.
- **The program** prints every table of the paper and compares 141 figures with the data. It ends with an error if one does not agree.
- **The title** has no subtitle any more. The old one called the paper "a motive-neutral referee".

**What was wrong in version 0.1.1**

- **Independent checks.** It counted 2 of 12 claims with an independent check, both Anthropic's. By its own rule none has one. Redwood Research disputes one of them, read as a claim about Anthropic, and arXiv 2607.07663 only repeats the other. So the average mark of 0.50 was too high. `CORRECTIONS_v0_to_v0.1.md` still repeats the old count and the old average.
- **Outside studies.** It said that outside measurements sit well below the companies' figures. Only Redwood Research's estimate for merged lines at Anthropic does, and its estimate for all useful code is higher. The study in Science and METR's trial measure something else.
- **GPT-5.3-Codex.** It said that the model had no rating for AI self-improvement. The system card of the same day has one: below High. Its High rating for cybersecurity was a precaution.
- **An engineer's remark.** It read "most of our code" as the share that AI writes at Anthropic. The remark was about the part that one model, Opus 4.7, writes.
- **Entry rule.** The old rule asked for a share of code or research work, from an executive or an official document. For 6 of the 12 the claim is no such share, one speaker is an engineer, and one claim names no speaker.
- **Organisations.** The limits section of both papers says ten. `claims_v0.1.csv` holds claims from eight: Amazon, Anthropic, Google, Meta, Microsoft, OpenAI, Salesforce and Snap.
- **Sources.** 11 of the 12 claims were traced to a primary document or recording. The twelfth rests on a report in TIME. Speakers were confirmed by ear for Salesforce only.
- **Counts about version 0.** It said that 3 counts in version 0 were wrong when published and that 2 claims already public had been missed. It was 2 counts and 3 claims. The 2 counts, both given as 0 of 8, are the claims with an exact denominator (C-02) and the claims about AI research (C-03).
- **Missing from `CORRECTIONS_v0_to_v0.1.md`.** The date of the Brockman talk (C-01) and the source of Google's 75% (C-17). The heading "Withdrawn" in that file is empty; the statements of version 0 that were withdrawn are listed in C-01, C-02, C-03 and C-13. The file also says that the date of the Anthropic Institute's piece comes from the document itself; it does not.
- **Meta's date.** `claims_v0.1.csv` said "in 2026". The words of April 2025 are "in the next year", so the date passed in April 2026.
- **Google's model.** The README, `SOURCES.md` and `CORRECTIONS_v0_to_v0.1.md` said that it helped with retrieval, calculation and drafting. By the author's records it reviewed the draft.
- **OpenAI's model.** The statement of interests of version 0.1 named only Anthropic and Google as makers of the models used. By the author's records a model of OpenAI reviewed version 0.1.1 before release, as its paper said.
- **The program.** `reproduce_v0.1.py` says that hashes matched even when it checked none.

## Open points of versions 0.1 and 0.1.1

- **The date of the Anthropic Institute's piece is not confirmed.** The scorecard says 4 June 2026, from press reports. The saved page gives no date; its "As of May 2026" belongs to the figure, not to the piece.
- **Sources of version 0.1.1 that version 0.2 no longer uses.** Three supported no row: AIRA2 (arXiv 2603.26499), ResearchGym (arXiv 2602.15112) and the suite of arXiv 2606.07462. For the Salesforce interview the register gave `bloomberg.com`; the transcript came from the posted video, whose address the row did not name.

## Corrections to version 0

- **C-01.** Greg Brockman of OpenAI made his claim on 20 April 2026, not in January 2026.
- **C-02.** Version 0 said that no claim states what its percentage is of. The Anthropic Institute's piece did, and it was public before the deposit.
- **C-03.** Version 0 said that no claim isolates the research loop. OpenAI's post of 5 February 2026 did.
- **C-08.** Version 0 did not search the time before its deposit for claims it did not hold yet, and so missed three that were public.
- **C-10.** The scale of `motive_tier` was turned round: 1 is now the least incentive, 5 the strongest. Turn a tier of version 0 round before you compare. For `sequoia_brockman_ascent` the tier describes the claim, not the event page that gives its date.
- **C-13.** OpenAI's figure is about the code of the listeners, not OpenAI's own, and the speaker hedged it. The talk gives no figure for OpenAI's own code.
- **C-17.** Version 0 named two sources together for Google's 30% and 75%, the earnings call for the first quarter of 2025 and a Google blog, and did not say which figure came from which. The 75% comes from Sundar Pichai's post of 22 April 2026.

## Notes that the data files of version 0.1 refer to

- **C-09.** The Anthropic Institute's piece states its factor of eight in two ways: per day against 2024, and per quarter against 2021 to 2025. These cannot be one measurement, and the piece does not say which counts. The graded claim is the share of merged code, so no score changes.
- **C-14.** Anthropic gave three levels within about six weeks: "most" of its code and no manually written code anywhere at the company, both in one talk on 20 April 2026, and more than 80% of merged code in the later piece. They do not count as sources for one another. "Most" was misread there; see version 0.2, "An engineer's remark".
- **C-16.** Salesforce's figure changes its meaning during the interview. Marc Benioff first speaks of productivity of 30 to 50%. The interviewer turns this into AI doing 30 to 50% of the work, and he takes it over.
- **C-19.** One recording supports two rows. Microsoft's 20 to 30% covers some of its projects, not all repositories, and its acceptance rate is another measure. Meta's figure is a target, not a measurement. Whether it means the development of Llama or all development can be read both ways; the row counts as research loop, and the claims file keeps both readings.
