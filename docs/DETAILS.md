# Notes on 58 Company Claims about How Much Work AI Does: files and history

Full version 0.2 file table, older files list and further corrections summarised in [README.md](../README.md).

## Data files

| File | Contents |
|---|---|
| `Company_Claims_on_AI_Work_v0.2.md` | The paper. |
| `claims_v0.2.csv` | The 58 claims: the words of the source, who spoke, the measure counted, the marks and the reason for each. |
| `changes_v0.2.csv` | The eight companies that gave AI's share of their code for two dates. |
| `forecasts_v0.2.csv` | The five forecasts whose date has passed, and the evidence found for each. |
| `red_lines_v0.2.csv` | The six lines that OpenAI, Anthropic and Google DeepMind drew for AI in their own research. |
| `deepmind_pull_requests_v0.2.csv` | Google DeepMind's monthly shares, read by eye from a figure in its report of October 2026. |
| `facts_v0.2.csv` | Every other statement that the paper takes from a source, with the words that carry it. |
| `paper_figures.csv` | 141 figures as the paper prints them, each with the count or the words of a source that it has to agree with. |
| `companies_searched_v0.2.csv` | The 38 companies, how much was read for each, and why some have no claim. |
| `calls_read_v0.2.csv` | The 330 transcripts of calls and stage talks that were searched, with addresses. |
| `documents_read_v0.2.csv` | The 132 letters, slides and transcripts from the companies' investor pages that were searched, with addresses. |
| `source_register.csv` | The 94 sources: publisher, address, the day each was read and the hash of the copy. |
| `ENTRY_RULE.md` | The rule for the choice of claims, written before the search, and the points settled during and after it. |
| `reproduce_v0.2.py` | Prints every table, mark and count of the paper and compares the 141 figures. |

The PDF is in the Zenodo record.

## Older files and further corrections

### Older files

These stay as history. Where they differ from the files above, the files above hold.

- `CHANGELOG.md`: the corrections, version by version. Where its sections differ, the one for version 0.2 holds.
- `AI_Automation_Claims_Scorecard_v0.1.1_2026-08-18.md`: the paper before this one.
- `AI_Research_Automation_Scorecard_v0.1_2026-08-13.md`: the same text as version 0.1.1 under an older title and subtitle.
- `claims_v0.1.csv` and `triggers_v0.1.csv`: the data of version 0.1.1. `red_lines_v0.2.csv` and `forecasts_v0.2.csv` have taken the place of the second.
- `reproduce_v0.1.py`: it still prints the wrong count of independent checks, and says that hashes matched even when it checked none.
- `SOURCES.md`: a guide to the 18 sources of August 2026.
- `CORRECTIONS_v0_to_v0.1.md`: kept as published. It is not complete; use `CHANGELOG.md`.
- `COI_v0.1.md`: an old statement of interests. The one in the paper has replaced it.
- `LICENSE`: the full text of CC BY 4.0.

### Further corrections, not in the paper

- Version 0.1.1 said that 3 counts in version 0 were wrong when published, and that 2 claims already public had been missed. It was 2 counts and 3 claims. Its corrections file repeats the wrong count of independent checks and the wrong average.
- The README, the guide to the sources, the corrections file and the Zenodo page of version 0.1.1 said that a Google model helped with retrieval, calculation and drafting. By the author's records it reviewed the draft, as the paper said.
