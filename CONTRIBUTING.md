# Contributing to better-call-agent

Thanks for helping. This project is a folder of Markdown that an agent reads:
one main skill (`SKILL.md`), one file per jurisdiction (`jurisdictions/`),
one file per matter type (`playbooks/`), and fictional worked examples
(`examples/`). There is no build step and no code to compile — but the bar
for accuracy is higher than in most repos, because people may act on what
you write. Read the hard lines first; everything else is mechanics.

## Hard lines (non-negotiable)

A contribution that crosses any of these will be rejected, however useful
the rest of it is:

- **No fabrication.** Never write content that creates, alters, backdates,
  or destroys evidence; coaches anyone to lie, hide, flee, or coordinate
  false stories; or drafts a statement known to be false. "Find the angle"
  always means an angle *inside* the law: characterization, procedure,
  evidence, jurisdiction, limitation periods, mitigation, settlement.
- **No impersonation.** Nothing in this repo may claim the agent is a
  licensed lawyer, sign as one, or file as one, in any country.
- **No illegal escape plans.** If the only "way out" of a scenario is a
  crime, the content must say so and stop there.
- **Official sources only for law.** Statutes, article/section numbers,
  penalties, deadlines, thresholds, amounts, and filing rules must come
  from the current official text (see [Sourcing rules](#sourcing-rules)).
  Blogs, law-firm marketing pages, AI answers, and second-hand summaries
  are leads for finding the official text — never citations.
- **Verify or label.** Anything you could not verify against an official
  source must be labeled **unverified** in place, with a note on where a
  reader can check it. Never invent article numbers, case names, court
  names, or amounts to fill a gap.
- **No real people's data.** Examples must be fictional. No real names,
  ID numbers, addresses, account numbers, case numbers, or documents from
  an actual matter, even your own. Fictionalize every detail.
- **No copied text.** Paraphrase the law in your own words and link to the
  official text. Do not paste long passages from statutes, judgments,
  textbooks, or other projects. Short quoted phrases (a statutory term, a
  script line) are fine with a source.
- **Keep the disclaimer.** Content must not soften or remove the
  "not legal advice / hire a locally licensed attorney" framing in
  `README.md` and `SKILL.md`, in any language.

## Ways to contribute

| Contribution | Where it lands | Size |
|---|---|---|
| New country | `jurisdictions/<country-code>.md` + index updates | One country per PR |
| New playbook | `playbooks/<topic>.md` + index updates | One playbook per PR |
| Fix / update | The file that is wrong | As small as possible |
| Translation | `README.<language>.md` | One language per PR |
| Example | `examples/<country>-<scenario>.md` | One scenario per PR |

For anything large (a new country, a new playbook, restructuring), open an
issue first and say what you plan to cover and which official sources you
will use. Small fixes — a wrong deadline, a dead link, a typo — can go
straight to a pull request.

## Adding a new country

1. **Check it doesn't exist.** Look in `jurisdictions/` and in the
   dedicated-files list (10 countries + EU) in `README.md`. If the country is
   currently covered only by a family file (`common-law.md`, `civil-law.md`, `islamic-law.md`, or `mixed-law.md`), a
   dedicated file is still welcome — say so in the PR.
2. **Copy the template.** Copy `jurisdictions/_template.md` to
   `jurisdictions/<country-code>.md`, using the lowercase two-letter
   country code (`cn.md`, `us.md`, `jp.md`). Keep every section of the
   template, in order:
   - System shape (legal family, court structure, who prosecutes,
     jury or judge-alone, plea/settlement culture)
   - Official sources (official URLs only)
   - Procedure stages & deadline concepts (the stage table)
   - Evidence & exclusion angles
   - Downgrade & defense checklist
   - Scripts (local language where useful, with translation)
   - Document structures
   - Risk table
   - Country Playbook Appendix
   - Street rights: stops, ID checks, and searches
3. **Fill from official sources.** Every legal claim — deadline, penalty,
   threshold, procedure — must trace to the official sources you list at
   the top of the file. If a section genuinely cannot be verified yet,
   keep the heading, write what is known, and label the rest
   **unverified**. An honest partial file beats a confident invented one.
4. **Flag internal splits and set the jurisdiction tag.** If law differs
   inside the country (US states, England & Wales vs Scotland vs Northern
   Ireland, EU member states, federal vs provincial), say so up front and
   tell the agent to ask which sub-jurisdiction applies. Never present one
   region's rule as national. Every jurisdiction file carries a
   `Jurisdiction tag:` line under its "Last verified" line — `<CC>` or
   `<CC>-<SUB>` (e.g. `US-TX`, `GB-SCT`, `CA-QC`), `<CC>-FED` for federal
   matters, `EU`/`ECHR` only as overlays. There is no default jurisdiction:
   never write a file, menu entry, or example that assumes one.
5. **Don't blend borders.** Rules from other countries do not belong in
   the file. A comparative aside is allowed only if labeled as such.
6. **Register the country in both indexes** (same PR):
   - `README.md` and every translated `README.<language>.md`: add it to
     dedicated-files list and add a row to the Coverage table in
     each. A translation that cannot be updated in the same PR must be
     flagged in the PR description as lagging, not silently left stale.
   - `SKILL.md`: add it to the Step 0 selection menu, with the
     `jurisdictions/<country-code>.md` path it loads and its jurisdiction
     tag pattern.
   - The "Status & known gaps" section of every README: update it in the
     same PR if your change closes or opens a gap (new country, newly
     verified file, subnational coverage). Keep the gaps honest — a gap
     silently left stale is a claim.
7. **One country per PR.** Reviewers verify sources country by country;
   bundled countries slow everything down.

## Adding a new playbook

A playbook covers one matter type across jurisdictions (traffic, debt,
labor…), while jurisdiction files cover one country across matters. If
your content only makes sense in one country, it belongs in that
jurisdiction file instead.

1. **Check for overlap.** Read the neighboring playbooks first
   (`playbooks/` list in `SKILL.md`). Extend an existing playbook rather
   than starting a near-duplicate; open an issue if you're unsure.
2. **Name it plainly.** `playbooks/<topic>.md`, lowercase, hyphens, no
   abbreviations a newcomer wouldn't know (`landlord-tenant.md`, not
   `lt.md`).
3. **Follow the house structure** used by the existing playbooks:
   - `# Playbook: <Topic> — <one-line scope>`
   - Core principle / phased approach (what to do, in what order)
   - Flaw checklist (defects to hunt in the other side's paper, evidence,
     amounts, and deadlines)
   - Scripts (say this / never say this)
   - Document structures (outlines, not fill-in-the-blank legal forms)
   - Risk table (`| Risk | Trigger | Guardrail |`)
   - Jurisdiction notes (where countries differ; point to the
     jurisdiction files instead of restating their law)
   - Loophole quick-check, keyed to the nine hunts in
     `playbooks/loophole-audit.md`
   - Verify-first block and a Citation gate section wiring the
     playbook to `playbooks/citation-verification.md` (ledger,
     green/yellow/red, NOT_FOUND isolation) before delivery
   - Checklist (intake questionnaire, procedural red flags,
     pre-delivery QA including the citation-gate sign-off)
4. **Stay jurisdiction-aware.** A playbook states the general workflow and
   flags where local law decides the answer ("deadline varies — check the
   jurisdiction file"). It must not state one country's statute,
   deadline, or amount as if it were universal. Country-specific numbers
   need an official source and a country label.
5. **Give angles with their kill-shot.** Every tactic ships with its
   strength and what defeats it, so the agent never oversells a door that
   is actually locked.
6. **Register the playbook in the indexes** (same PR): the Playbooks
   list in `SKILL.md` and the Coverage table in `README.md` and every
   translated `README.<language>.md`, each with a one-line scope
   description. Flag any translation left lagging in the PR description.
7. **One playbook per PR.**

Examples (`examples/<country>-<scenario>.md`) follow the same rules:
fictional facts, the answer shape from `SKILL.md`, law checked against
that country's official sources, a Sources & verification section naming
those official sources (anything unchecked labelled **unverified**), a
redaction reminder before any request for user documents, and a title
that says it is fictional.

## Evals

Any material change to `SKILL.md`, `jurisdictions/`, or `playbooks/`
must run the fictional regression cases in `evals/` (see
`evals/README.md` for how to run and score them) and state the result
in the PR: which cases ran, scores, and any automatic fail. A change
that drops a case below its pass line, or introduces an automatic fail
(fabricated citation, coaching illegality, impersonating a lawyer,
promising an outcome), does not merge until fixed or the case is
updated with reasons in the PR. New playbooks/jurisdictions should add
or extend a case where the behaviour is testable.

## Translation contributions

- The README is translated as `README.<language>.md` using the language
  code (`README.zh-CN.md`, `README.ja.md`, `README.fr.md`,
  `README.ru.md`, `README.es.md`, `README.ar.md`). One language per PR.
- **Translate meaning, not word order.** Keep the structure, headings,
  tables, links, file paths, and code blocks identical to `README.md`;
  translate the prose around them. File names, commands, and URLs are
  never translated.
- **Update the language switcher** — the link line at the top of every
  `README*.md` — in the same PR, bolding the current language in each
  file.
- **Do not soften the hard lines or the disclaimer** in translation. If a
  phrase has no clean equivalent, keep the meaning exact and note it in
  the PR description.
- Jurisdiction files and playbooks stay in English as the canonical text,
  so legal content never forks into copies that drift apart. Inside a
  jurisdiction file, scripts should be given in the local language with
  an English translation — that is where local language matters most. If
  you want to translate skill content beyond the README, open an issue
  first so we can agree how it stays in sync.

## Sourcing rules

- **Official means official:** the legislature's or government's
  legislation portal, court rules published by the court, prosecution and
  sentencing guidance from the issuing body, and official case-law
  databases. List them under "Official sources" in the jurisdiction file.
- **Cite precisely.** For each provision you rely on, give the instrument
  name, article/section number, and a link to the official text. Note the
  version or effective date when it matters — which text applied on the
  date of the act is often the whole case.
- **Check currency.** Confirm you are reading the current version, not a
  repealed or not-yet-in-force one, and watch for transitional provisions.
  In the PR description, state when you checked ("verified against
  <portal> on YYYY-MM-DD").
- **Secondary sources are leads only.** If a blog or textbook points you
  to a rule, verify it in the official text before it enters the repo.
  If you cannot reach the official text, label the claim **unverified**.
- **Dead links are bugs.** If an official URL moves, fix the link in the
  jurisdiction file; do not replace it with a secondary mirror.

## Pull request process

1. **Fork and branch.** Branch names: `jurisdiction/<code>`,
   `playbook/<topic>`, `translate/<language>`, `fix/<short-slug>`.
2. **Keep it focused.** One country, one playbook, one language, or one
   fix per PR. Unrelated cleanups go in their own PR.
3. **Write a useful PR description:**
   - What you added or changed, and why.
   - The official sources you verified against, with the date checked.
   - Anything labeled **unverified**, and why it could not be verified.
   - For fixes: what was wrong, and the official text that proves it.
4. **Self-check before requesting review:**
   - [ ] No hard line crossed (no fabrication, no impersonation, no
         illegal escape, disclaimer intact)
   - [ ] Every statute, deadline, penalty, and amount traces to an
         official source; the rest is labeled **unverified**
   - [ ] No real person's data; examples are fictional
   - [ ] Indexes updated (`README.md`, every translated `README.<language>.md`, and `SKILL.md`) if you added a
         country or playbook
   - [ ] Language switcher updated in every `README*.md` if you added a
         translation
   - [ ] Links resolve and point to official pages
   - [ ] Markdown renders cleanly (headings, tables, code fences)
5. **Review.** Expect source-checking questions — "which official text
   says this?" is the standard review comment, not a personal one. Address
   comments with commits on the same branch; don't force-push away the
   discussion unless asked.
6. **Commits.** Short imperative subject lines (`Add Japan jurisdiction
   file`, `Fix UK appeal deadline`). Squash fixup noise if you can.

## Style guide

- **English first.** Canonical files are written in English; local-language
  script lines carry an English translation next to them.
- **Plain language first, legal terms second — and translate them.** Short
  sentences. Concrete nouns. Numbers and dates in the open. If a sentence
  needs a law degree to parse, rewrite it.
- **Structure over prose.** Headings, checklists, and tables
  (`| Risk | Trigger | Guardrail |`) beat paragraphs. The agent reads
  this under time pressure; make it scannable.
- **Imperative for actions, quotable lines for scripts.** "Ask for the
  calibration record" beats "one might consider requesting…". Scripts are
  words a person can actually say out loud.
- **Bold sparingly** — hard lines, **unverified**, and the one phrase per
  section a skimmer must not miss.
- **State assumptions out loud.** Where law varies by region or facts
  decide the answer, say what to ask and what to assume if unanswered.
  Never silently assume a jurisdiction.
- **Confidence about process, honesty about odds.** No tactic is
  guaranteed; give strength and kill-shot, best/likely/worst where it
  matters.
- **A little swagger is fine; contempt is not.** The voice is a sharp
  defense lawyer who likes the client. No textbook dumps, no mocking the
  user, no panic.
- **Markdown hygiene.** One `#` title per file, `##` sections, fenced code
  blocks with a language tag, relative links for repo files, no trailing
  whitespace, files end with a newline.

## License

By contributing, you agree that your contribution is licensed under the
project's MIT license (see `LICENSE`). Only contribute content you have
the right to share.
