#!/usr/bin/env python3
"""
Notes on 58 Company Claims about How Much Work AI Does, version 0.2: prints every table, mark and count of the paper from the data files beside it,
and compares them, and the figures cited from sources, with the figures that the paper prints.

    python3 reproduce_v0.2.py

Python 3 only, no network. The last line says whether all figures agree with the paper. If one does not, or if the data have a fault
(a claim without words, source or reason, an unknown mark, a date outside the period), the program names it and ends with an error.

AI disclosure: this program was drafted with AI assistance; the work was directed by the author.

The mark, an unweighted convenience index and no validated metric: yes = 1, partial = 0.5, no = 0 for each of four tests
(base_defined, externally_audited, reproducible, independently_confirmed). method_published and about_ai_research are never scored.
"""
import collections, csv, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
START, END = "2025-12-24", "2026-12-24"
TESTS = ("base_defined", "externally_audited", "reproducible", "independently_confirmed")
SCORE = {"yes": 1.0, "partial": 0.5, "no": 0.0}
KINDS = ("share of code", "share of other work", "output or speed", "forecast")
MONTHS = "January February March April May June July August September October November December".split()
faults = []


def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


claims, changes, forecasts = read("claims_v0.2.csv"), read("changes_v0.2.csv"), read("forecasts_v0.2.csv")
lines, facts, pulls = read("red_lines_v0.2.csv"), read("facts_v0.2.csv"), read("deepmind_pull_requests_v0.2.csv")
searched, calls, documents = read("companies_searched_v0.2.csv"), read("calls_read_v0.2.csv"), read("documents_read_v0.2.csv")
sources = {r["source_id"]: r for r in read("source_register.csv")}
printed = read("paper_figures.csv")


def month(day):
    if not day[:4].isdigit(): return day
    year, number = day.split("-")[:2]
    return f"{MONTHS[int(number) - 1]} {year}"


def full_day(day):
    parts = day.split("-")
    return (f"{int(parts[2])} " if len(parts) > 2 else "") + month(day)


def head(text): print("\n" + text + "\n" + "-" * len(text))
def one(company): return "Google" if company == "Google DeepMind" else company
def link(day, source): return f"[{day}]({sources[source]['url']})" if source in sources else day


def share(row, *columns): return sum(float(row[c]) for c in columns)


def count():
    """every count that the paper prints, by the name that paper_figures.csv uses"""
    of = lambda kind=None, mark=None: sum((kind is None or r["kind"] == kind) and (mark is None or r["base_defined"] == mark) for r in claims)
    way = lambda words: sum(words in r["read_in"] for r in claims)
    month_row = {r["month"]: r for r in pulls}
    ai = ("ai_wrote_all_under_3_human_turns", "ai_wrote_over_98_under_10_human_turns", "ai_wrote_over_75")
    return dict(
        claims=len(claims), companies=len({one(r["company"]) for r in claims}), names=len({r["company"] for r in claims}),
        exact=of(mark="yes"), in_part=of(mark="partial"), none=of(mark="no"),
        average=f"{sum(SCORE.get(r[t], 0.0) for r in claims for t in TESTS) / len(claims):.2f}",
        method=sum(r["method_published"] == "yes" for r in claims),
        exact_with_method=sum(r["method_published"] == "yes" and r["base_defined"] == "yes" for r in claims),
        exact_without_precaution=sum(r["base_defined"] == "yes" or "by the rule alone this would be a yes" in r["reason"] for r in claims),
        code_claims=of("share of code"), code_exact=of("share of code", "yes"), code_other=of("share of code") - of("share of code", "yes"),
        work_claims=of("share of other work"), work_exact=of("share of other work", "yes"), work_support=sum(r["about_customer_support"] == "yes" for r in claims),
        output_claims=of("output or speed"), output_exact=of("output or speed", "yes"), output_part=of("output or speed", "partial"), output_none=of("output or speed", "no"),
        forecasts_open=of("forecast"), forecasts_passed=len(forecasts),
        two_dates=len(changes), kept_higher=sum(r["same_base"] == "yes" and r["second_figure"] == "higher" for r in changes), base_changed=sum(r["same_base"] == "no" for r in changes),
        searched=len(searched), makers=sum(r["group"].startswith("maker") for r in searched), others=sum(r["group"].startswith("other") for r in searched),
        without_claim=sum(r["claims_in_set"] == "0" for r in searched),
        transcripts=len(calls), companies_with_transcripts=len({r["company"] for r in calls}), documents=len(documents), companies_with_documents=len({r["company"] for r in documents}),
        read_in_transcripts=way("of a call"), read_in_recordings=way("recording"), read_in_tracker=way("another site"), read_in_press=way("press report"), sources=len(sources),
        deepmind_september=f"{share(month_row['2026-09'], *ai):.0f}", deepmind_april=f"{share(month_row['2026-04'], *ai):.0f}",
        deepmind_not_whole=f"{100 - share(month_row['2026-09'], ai[0]):.0f}")


def check_data():
    seen = set()
    for r in claims:
        if not r["words_of_the_source"] or not r["source_url"] or not r["reason"]: faults.append(f"claim {r['claim_id']}: words, address or reason missing")
        if r["source_id"] not in sources: faults.append(f"claim {r['claim_id']}: its source is not in the register")
        if any(r[t] not in SCORE for t in TESTS): faults.append(f"claim {r['claim_id']}: unknown mark")
        if r["kind"] not in KINDS: faults.append(f"claim {r['claim_id']}: unknown kind")
        if not START[:len(r["said_on"])] <= r["said_on"] <= END: faults.append(f"claim {r['claim_id']}: outside the period")
        if (r["company"], r["kind"]) in seen: faults.append(f"claim {r['claim_id']}: second claim of one company and kind")
        seen.add((r["company"], r["kind"]))
    for r in sources.values():
        if not r["url"] or len(r["sha256"]) != 64: faults.append(f"source {r['source_id']}: address or hash missing")
    for r in forecasts:
        if r["due"] > END: faults.append(f"forecast of {r['made_by']}: not due yet")
    for r in lines:
        if r["crossed"] not in ("yes", "no"): faults.append(f"red line {r['lab']}, {r['line']}: unknown state")


def first_number(text):
    found = re.search(r"\d[\d,]*(?:\.\d+)?", text)
    return float(found[0].replace(",", "")) if found else None


def compare(counts):
    """each figure of paper_figures.csv against the count, or against the words of its source"""
    tables = {"claims_v0.2.csv": (claims, "claim_id", ("words_of_the_source",)), "facts_v0.2.csv": (facts, "fact_id", ("words_of_the_source",)), "changes_v0.2.csv": (changes, "company", ("earlier_words", "later_words"))}
    wrong = []
    for p in printed:
        if p["kind"] == "counted":
            good, found = str(counts.get(p["row"])) == p["printed"], counts.get(p["row"], "no such count")
        else:
            rows, key, columns = tables[p["file"]]
            words = " ".join(r[c] for r in rows if r[key] == p["row"] for c in columns)
            found, value, target = p["in_source"], first_number(p["in_source"]), first_number(p["printed"])
            places = len(p["printed"].split(".")[1]) if "." in p["printed"] and p["printed"].replace(".", "").isdigit() else 0
            if p["in_source"] not in words: good, found = False, "words not found in the source"
            elif p["relation"] == "same": good = p["printed"].rstrip("x") in p["in_source"]
            elif p["relation"] == "rounded": good = round(value, places) == target
            elif p["relation"] == "per cent of 1": good = round(100 * value, places) == target
            elif p["relation"] == "millions": good = round(value / 1e6, places) == target
            else: good = p["relation"] == "in words"
        if not good: wrong.append(f"{p['place']}: {p['figure']}: the paper has {p['printed']}, the data have {found}")
    return wrong


def table_of_claims(kind):
    print("| Company | Claim | Said in | Base defined |\n|---|---|---|---|")
    for r in claims:
        if r["kind"] == kind: print(f"| {r['company']} | {r['claim']} | {link(month(r['said_on']), r['source_id'])} | {r['base_defined']} |")


def main():
    check_data(); n = count()
    head("The four tests")
    print(f"{n['claims']} claims of {n['companies']} companies ({n['names']} names, Google and Google DeepMind apart)")
    for t in TESTS:
        c = collections.Counter(r[t] for r in claims); print(f"  {t:<24} yes {c['yes']}, partial {c['partial']}, no {c['no']}")
    for k in KINDS:
        c = collections.Counter(r["base_defined"] for r in claims if r["kind"] == k); print(f"  base_defined, {k:<20} yes {c['yes']}, partial {c['partial']}, no {c['no']}, of {sum(c.values())}")
    print(f"  average mark {n['average']} of 4; a published method: {n['method']}, {n['exact_with_method']} of them with an exact base; about customer support: {n['work_support']}")
    for k in KINDS: head(k[0].upper() + k[1:]); table_of_claims(k)
    head("Companies that gave their share of code for two dates")
    print(f"{n['two_dates']} companies: another base {n['base_changed']}, the same base {n['two_dates'] - n['base_changed']}; a higher share on the same base {n['kept_higher']}: " + ", ".join(r["company"] for r in changes if r["same_base"] == "yes" and r["second_figure"] == "higher"))
    print("On another base a higher figure does not show a higher share.\n")
    print("| Company | Earlier figure | Later figure | Same base |\n|---|---|---|---|")
    for r in changes: print(f"| {r['company']} | {r['earlier_figure']} ({link(month(r['earlier_said_on']), r['earlier_source_id'])}) | {r['later_figure']} ({link(month(r['later_said_on']), r['later_source_id'])}) | {r['same_base']} |")
    head("Forecasts whose date has passed")
    print("| Forecast | Made by | Due by | Outcome |\n|---|---|---|---|")
    for r in forecasts: print(f"| {r['forecast']} | {r['made_by']}, {link(month(r['said_on']), r['source_id'])} | {month(r['due'])} | {r['outcome']} |")
    head("The labs' own red lines")
    print("| Lab | Line | Meaning | Crossed | Latest statement |\n|---|---|---|---|---|")
    for r in lines: print(f"| {r['lab']} | {r['line']} | {r['what_it_means']} | {r['crossed']} | {link(full_day(r['latest_statement_on']), r['statement_source_id'])}{', ' + r['note'] if r['note'] else ''} |")
    head("Google DeepMind, per cent of pull requests")
    for r in pulls: print(f"  {r['month']}: AI wrote more than 75% of the code in {share(r, *[c for c in r if c != 'month']):.1f}; handed over whole {r['ai_wrote_all_under_3_human_turns']}")
    head("What was searched")
    print(f"{n['searched']} companies, {n['makers']} makers of large AI models and {n['others']} others; no claim that fits at {n['without_claim']}: " + ", ".join(sorted((r["company"] for r in searched if r["claims_in_set"] == "0"), key=str.lower)))
    print(f"{n['transcripts']} transcripts of {n['companies_with_transcripts']} companies; {n['documents']} letters, slides and transcripts of {n['companies_with_documents']}; {n['sources']} sources in the register")
    wrong = compare(n); print()
    for w in faults: print("FAULT IN THE DATA:", w)
    for w in wrong: print("DOES NOT AGREE:", w)
    counted = sum(p["kind"] == "counted" for p in printed)
    if faults or wrong:
        print(f"{len(printed) - len(wrong)} of {len(printed)} figures agree with the paper; {len(faults)} faults in the data."); return 1
    print(f"All {len(printed)} figures agree with the paper: {counted} counted from the data, {len(printed) - counted} found in the words of their sources."); return 0


if __name__ == "__main__": sys.exit(main())
