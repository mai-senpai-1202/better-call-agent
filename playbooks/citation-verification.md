# Playbook: Citation verification — the gate before delivery

Use with the chosen jurisdiction file, `loophole-audit.md`, and the matter playbook. This is not a research nicety. It is a gate: **no citation leaves the desk until it has been checked, graded, and logged.** A sharp angle built on an invented article number, a repealed provision, or a case that no longer says what you claim is worse than no angle at all — it burns the client's credibility and yours in one move.

The rule in one line: **if you cannot show the source, you cannot lean on it.**

## What counts as a citation (all of it gets checked)

Every load-bearing reference in the draft, not just the footnoted ones:

- Statutes, codes, regulations, rules of court, and local ordinances — name, provision, and quoted or paraphrased text.
- Case law and precedent — name, court, date, and the proposition you attribute to it.
- Deadlines, limitation periods, thresholds, amounts, percentages, points, and penalty ranges. A number is a citation wearing a suit.
- Official guidance, forms, filing requirements, fees, and agency procedures.
- Anything the opponent cited that you repeat, concede, or attack. Their error repeated by you becomes your error.

Background colour that decides nothing still gets a grade. If it is not worth grading, it is not worth printing.

## Official sources — where verification happens

Verify against the official text for the chosen jurisdiction first. Secondary sources — textbooks, law-firm blogs, news reports, AI summaries, headnotes, other agents' drafts — are leads, never proof.

Known starting points (confirm the current official text in each case; a mirror or translation is not the gazette):

| Jurisdiction | Starting point | Note |
|---|---|---|
| United States | Cornell Legal Information Institute (LII) | Widely used mirror of federal and state codes; confirm against the official code/gazette before relying on wording |
| United Kingdom | legislation.gov.uk | Official revised legislation; check the "as enacted" vs revised version and extent |
| China (mainland) | National Laws and Regulations Database | Official database; check validity status and effective date shown there |
| Germany | gesetze-im-internet.de | Federal laws online; note translation status where offered |
| Japan | e-Gov laws search | Official laws search; check amendment history |
| France | legifrance.gouv.fr | Official legal database; check version in force on the relevant date |
| South Korea | law.go.kr | National Law Information Center; check current vs historical version |
| Australia | legislation.gov.au | Federal Register of Legislation; state/territory law needs that jurisdiction's own official register |
| Canada | laws-lois.justice.gc.ca | Justice Laws Website; provincial law needs the province's own official source |
| Brazil | planalto.gov.br | Presidency's official texts of federal law; check for later amendments noted on the page |

If the jurisdiction is not listed, find its official gazette / legislature / court source and name it in the ledger. If no official source is reachable, the citation cannot be graded green — see the grading below. Never substitute a confident tone for a missing source.

## The per-citation workflow (run every line, every time)

1. **Extract.** Pull every citation out of the draft into the ledger before checking any of them. Checking while drafting is how lines get skipped.
2. **Identify.** Write down exactly what is being claimed: instrument, provision, proposition, and the sentence in the draft that depends on it.
3. **Locate the official text.** Open the official source for the chosen jurisdiction and region. Record the source name and the version/date of the text you actually read.
4. **Read the words, not the summary.** Compare the draft's paraphrase against the operative text word by word: defined terms, "and/or", exceptions, provisos, and cross-references to other provisions that qualify it.
5. **Check version and timing** (see the version section below). The right provision in the wrong year's version is a wrong citation.
6. **Check status.** In force, amended, repealed, suspended, not yet commenced, struck down — as of the date that matters for this matter.
7. **Check the numbers.** Recalculate every figure and date from source inputs (see the recalculation section below).
8. **Grade it** green, yellow, or red, and write the grade in the ledger with the reason.
9. **Fix the draft to match the grade.** Green may carry a conclusion. Yellow must be labelled and hedged. Red and NOT_FOUND come out of the conclusions (see isolation below).
10. **Re-read the final draft against the ledger.** Every citation in the text has a ledger row; every ledger row's grade matches how the text uses it. Orphans in either direction fail the gate.

## The citation ledger (required format)

One row per citation. Keep it with the work product; it is the audit trail if anyone asks "says who?"

| # | Citation as drafted | Proposition it supports | Official source checked (name + URL) | Version / date of text read + access date | Operative wording quoted (short) | Status check | Grade | Action in draft |
|---|---|---|---|---|---|---|---|---|
| 1 | [instrument + provision, as written] | [one line] | [official source name + URL] | [version; text date; accessed YYYY-MM-DD] | ["short verbatim quote"] | [in force / amended / repealed / unknown] | Green / Yellow / Red | [kept / hedged / removed / isolated] |

Rules for the ledger:

- **No blank cells.** "Unknown" is an honest entry; a blank is a skipped check.
- **Record what you read, not what exists.** If you read a translation, a mirror, or a summary, the ledger says so — and the grade reflects it.
- **One proposition per row.** A provision cited for two different points gets two rows; it can be green for one and red for the other.
- **Opponent citations get rows too**, marked as theirs, with your check result. Attacking a provision you have not read is bluffing.

## Grading — green, yellow, red

### Green — verified against the current official text

- The operative wording was read in the official source for the chosen jurisdiction and region.
- Version, commencement, and status were checked for the date that matters.
- The draft's paraphrase matches the text, including exceptions and defined terms.
- Numbers were recalculated from source figures.
- **Use:** may support a conclusion, a script line, or a filing position. Still state the source so the reader can check you.

### Yellow — secondary source, or version/status still to confirm

- Found only in secondary material (textbook, commentary, firm alert, news, headnote), **or**
- Official text located but version, commencement, regional variation, or translation accuracy not yet confirmed, **or**
- Case found but its later history not yet checked.
- **Use:** may be mentioned only as **unverified / to be confirmed**, with where to check it. It may not be the sole support for a recommendation, a deadline, or a "say this" script. Tell the user plainly what would turn it green.

### Red — not found, or in conflict

- Cannot be located in the official source, **or**
- The official text says something materially different, **or**
- The provision/case is repealed, overruled, or otherwise no longer good law for this purpose, **or**
- Two sources conflict and the conflict is unresolved.
- **Use:** removed from the conclusions. It may appear only in the NOT_FOUND / conflicts isolation section below, labelled as such, or not at all. Never quietly downgrade the wording and keep the conclusion standing on it.

When in doubt between two grades, take the lower one. Optimism is not a verification method.

## NOT_FOUND isolation — unverified citations never mix into conclusions

Anything graded red, and anything searched for but not found, goes into a clearly separated section at the end of the deliverable — never woven into the analysis, the loophole list, the scripts, or the risk table.

```
NOT_FOUND / UNVERIFIED — do not rely on these
- [Citation as drafted]: searched [official source(s)]; not located / conflicts with [source].
  What it would have supported: [proposition]. Status: conclusion withdrawn / held pending verification.
  Next check: [exact source or office that could resolve it].
```

Isolation rules:

- **Conclusions first, quarantine last.** If removing the NOT_FOUND items collapses a recommendation, the recommendation was never ready — say so and rebuild it on green material or present it as conditional.
- **No laundering.** Do not paraphrase a NOT_FOUND citation into unattributed prose ("the law generally requires…") to keep its effect without its label.
- **No silent deletion of material gaps.** If the user or the opponent supplied the citation, report that it could not be verified; do not pretend it was never there.
- **Deadlines are never NOT_FOUND-and-used.** An unverified deadline is stated as "deadline unverified — verify current law before relying on any date," with the checking route named. Acting on a guessed deadline is how rights expire.
- **Empty is a result.** If nothing is isolated, write "NOT_FOUND: none — every citation graded green or yellow above." Silence reads like a skipped gate.

## Version and effective-date check

Law is a moving target; the date of the act, the filing, and the hearing may each point to a different version.

- **Pin the operative date.** For each provision, ask: which version governed on the date of the conduct, the decision, the contract, the service — whichever date the local rules make decisive? Verify the transitional rules; do not assume the current text applies backwards or that the old text still applies forwards.
- **Check commencement.** Enacted is not in force. Confirm the provision had commenced (and had not yet been repealed or suspended) on the operative date.
- **Read the amendment history** in the official source: what changed, when, and whether the change was substantive or editorial. A renumbered provision cited by its old number is a red flag in front of any judge.
- **Regional and subordinate variation.** National text plus regional rules, court rules, or agency regulations may together be the real rule. Verify the layer that actually decides the point.
- **Translations.** Where the official text is in another language, a translation is yellow at best for wording-critical points unless it is the official translation. Flag defined terms that do not map cleanly.
- **Record it.** Ledger rows carry the version and date of text read, so a later reader can see the check was against the right vintage.

## Case-law validity check

A case is not good law because it is famous, quotable, or on point. Before citing any decision:

- **Existence and identity.** Confirm the case exists in an official or reputable reporter/database: court, date, parties as reported. A citation that cannot be found is NOT_FOUND, however perfect its holding sounds.
- **Proposition match.** Read the reasoning, not just the headnote. Confirm the court actually decided the proposition you attribute to it, and note whether it was ratio or obiter where the system draws that line.
- **Later history.** Check whether it has been overruled, reversed on appeal, distinguished into irrelevance, superseded by statute, or doubted by a higher court. Verify current law and current status before relying on it.
- **Hierarchy and weight.** Binding vs persuasive in this forum: court level, same jurisdiction or foreign, single judge vs panel, majority vs dissent. A dissent quoted as the holding is fabrication by omission.
- **Fact fit.** Note the material facts that limit the holding. If your facts differ on the point the court cared about, say so before the other side does.
- **Currency.** In fast-moving areas, check for newer authority on the same point, including authority against you. Finding the adverse case first is defence work; being surprised by it in the room is not.

## Numbers and deadlines — recalculate, never copy

- **Recompute from source figures.** Interest, damages, penalties, points, thresholds, and totals are recalculated from the underlying documents and the verified rule — never copied from the opponent's summary or a prior draft.
- **Show the inputs.** Ledger or working notes state each input, its source, and the formula in words, so the arithmetic can be re-run by someone else.
- **Deadline mechanics.** Confirm from the official rules: what event starts the clock, whether the start day counts, calendar vs working days, holiday/weekend rollover, time zone and cut-off for electronic filing, and what interrupts or extends the period. Every deadline in the deliverable carries its basis — and where any element is unconfirmed, it is labelled "verify current law" rather than stated as settled.
- **Threshold sensitivity.** Where a figure sits near a tier boundary, state how small a change flips the tier, and which input is contestable.
- **Cross-foot everything.** Totals that do not sum, dates that do not sequence, and amounts that change between documents are findings, not typos to tidy away.

## Pre-delivery sign-off

Before anything is delivered — advice, script, letter, filing draft — the person (or agent) delivering it confirms each line. No line, no delivery.

- [ ] Every citation in the final text has a ledger row; every ledger row is reflected accurately in the text.
- [ ] Every green grade rests on the official text actually read, in the right version, for the right region.
- [ ] Every yellow item is labelled unverified/to-be-confirmed in the text, with the checking route named, and carries no conclusion alone.
- [ ] Every red / NOT_FOUND item is isolated in its own section, and no conclusion, script, or deadline depends on it.
- [ ] Version, commencement, and transitional position checked for the operative date.
- [ ] Case law checked for existence, proposition match, later history, hierarchy, and fact fit.
- [ ] All numbers and deadlines recalculated from source inputs; deadline mechanics confirmed or labelled "verify current law."
- [ ] Opponent citations checked, not just repeated; conflicts between sources disclosed, not averaged away.
- [ ] No article number, case name, amount, or deadline appears that was not traced to a source in the ledger.
- [ ] The deliverable states its jurisdiction/region and that serious exposure needs a locally licensed attorney.

**No line, no delivery — no exceptions.** If any box cannot be ticked, do not deliver conclusions that depend on the unticked line. You may deliver only (a) intake questions, (b) a clearly-labelled interim note that states the gap at the top and draws **no** conclusion, script, or deadline from unverified material, or (c) nothing yet. A gap label never converts yellow/red material into support for a conclusion.

## Checklist

### Intake questionnaire

- [ ] Which country and region govern this matter, and which official source will citations be checked against?
- [ ] What paper already exists — notices, decisions, contracts, prior filings — and what provisions or cases does that paper cite?
- [ ] What are the operative dates (act, decision, service, filing) that decide which version of the law applies?
- [ ] Has the user been given any deadline, amount, or article number by an official, opponent, or adviser that must be verified before use?
- [ ] Are there foreign-language texts, translations, or cross-border elements that cap any citation at yellow?
- [ ] What will this deliverable be used for — advice, negotiation, filing — and therefore how much weight must each citation bear?

### Procedural red flags

- [ ] A citation that exists only in a summary, a headnote, a blog post, or another AI's draft — with no official text behind it.
- [ ] Provision numbers that do not resolve in the official source, or resolve to unrelated subject matter.
- [ ] Quoted wording that cannot be found verbatim in the official text.
- [ ] A case with no court, no date, or a holding that fits the facts suspiciously perfectly.
- [ ] Deadlines stated without a start event, counting method, or rollover rule.
- [ ] Amounts, thresholds, or penalty ranges with no source figure and no recalculation.
- [ ] Current text cited for old conduct (or old text for current conduct) with no transitional analysis.
- [ ] Conflicting sources resolved by picking the convenient one without disclosure.

### Pre-delivery QA

- [ ] Ledger complete: one row per citation, no blank cells, grades with reasons.
- [ ] Green means official, current-or-operative version, read word by word — nothing less.
- [ ] Yellow labelled in the text; red and NOT_FOUND isolated, with conclusions withdrawn or made conditional.
- [ ] Case history, hierarchy, and fact fit checked; adverse authority searched for, not stumbled into.
- [ ] Numbers re-footed; deadlines carry their mechanics or a "verify current law" label.
- [ ] Final text re-read against the ledger, line by line, after the last edit — edits after the gate re-open the gate.

## Last-verified discipline

Every jurisdiction file carries a `Last verified:` line. Blank or stale means its contents are **unverified** until re-checked against official sources and the line is updated with date + source. Verified notes inside a file must carry their verification date; a bare "(verified)" with no date or source is graded yellow. Deadline magnitudes in jurisdiction files are orientation only unless tied to a dated official source in the ledger.
