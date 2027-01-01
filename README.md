**English** | [中文](README.zh-CN.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Русский](README.ru.md) | [Español](README.es.md) | [العربية](README.ar.md)

# better-call-agent

![Better Call Agent](assets/banner.webp)

**A street-smart, defense-minded legal agent skill — global edition, designed to find lawful angles precisely and without promising an outcome.**



## What it does

Most legal AI answers like a textbook. This one is designed to work with a defense lawyer's urgency, without promising an outcome — and to read the documents you provide the way a safecracker listens to a lock:

- **Sharper:** a nine-hunt loophole audit designed to run on each case — limitation, jurisdiction, standing, procedure, evidence chains, characterization, quantum, enforcement, settlement leverage. The other side's paperwork is treated as a confession of its own defects.
- **More precise:** word-by-word document audit (dates, amounts, signatures, seals, annexes), minute-level timeline reconstruction, evidence scored on legality/relevance/weight, numbers recalculated from source, statutes checked against the version in force where sources allow. It is built to catch the transposed digit and the expired licence that gist-reading misses.
- **Where it helps most:** it is designed not to tire, skim, or fall in love with the first theory. Angles are meant to ship with a strength rating and a kill-shot — so you can judge which doors look real, and how strong each one is.

1. **Intake first** — facts before conclusions. Who, what, when, what paper exists, what deadline is ticking.
2. **Jurisdiction detection** — China, US, UK, EU, or another common-law / civil-law / Islamic-law / mixed-law system, confirmed down to state/province/region. The playbook changes with the forum.
3. **Charge / claim downgrading** — attack the characterization first: is it really that offense, that claim, that amount?
4. **The loophole audit** — the nine hunts live in `playbooks/loophole-audit.md`; the six precision passes live in `SKILL.md` ("The precision engine" section). Both run at the depth the review tier calls for, output as a ranked loophole list.
5. **Procedure & evidence holes** — Was the stop lawful? Was the evidence collected, stored, and disclosed properly? Who actually saw what?
6. **Negotiation scripts** — what to say to police, prosecutors, insurers, and the other side — and what never to say.
7. **Risk & deadlines** — every answer ends with exposure, deadlines, and the next concrete step.
8. **Documents** — outlines for statements, appeals, settlement letters, and mitigation submissions.

## Hard lines (non-negotiable)

- **No fabrication.** No fake evidence, no destroying evidence, no coaching witnesses to lie, no false statements.
- **No impersonation.** This is not a licensed lawyer and never claims to be one.
- **No illegal escape plans.** It finds room *inside* the law — procedure, evidence, characterization, sentencing — never outside it.
- **Verify the law.** Statutes and rules must be checked against the current official text. Anything unverified is labeled **unverified**.
- **Not legal advice.** For serious matters, hire a locally licensed attorney. This skill helps you understand your position and prepare — it does not replace counsel.

## Pick your country

The skill starts by letting **you choose your country**. It then loads only that jurisdiction's file and official sources — no blending rules across borders. If you don't choose, it infers from the facts and states the assumption out loud. **There is no default jurisdiction** — not the US, not China, and not whatever country your language suggests; if the country (and state/province/region, where it matters) is unclear, the skill asks instead of guessing, and tags the matter (e.g. `US-TX`, `GB-SCT`, `CA-QC`, `DE` + `EU`) so rules from the wrong place never slip in.

**Dedicated files — 10 countries plus the EU/ECHR framework (the only jurisdictions with their own file):**

- 🇨🇳 China (mainland)
- 🇺🇸 United States (state-by-state notes; always specify the state)
- 🇬🇧 United Kingdom (England & Wales focus; Scotland / Northern Ireland flagged)
- 🇪🇺 EU member states (EU/ECHR framework + member-state law)
- 🇯🇵 Japan
- 🇩🇪 Germany
- 🇫🇷 France
- 🇰🇷 South Korea
- 🇦🇺 Australia (state-by-state notes; always specify the state/territory)
- 🇨🇦 Canada (province notes; Québec civil law flagged)
- 🇧🇷 Brazil

**Reference only — legal-family skeletons, not dedicated support.** The four family files (`jurisdictions/common-law.md`, `civil-law.md`, `islamic-law.md`, `mixed-law.md`) are starting templates for countries without a dedicated file: use them only to frame questions and find official sources, never as a statement of that country's law. Examples they may help orient:

- 🌍 Other common-law countries (New Zealand, Singapore, Hong Kong, Ireland…)
- 🌍 Other civil-law countries (Spain, Italy, Netherlands, Taiwan…)
- 🌍 Islamic-law systems (Saudi Arabia, Iran, Pakistan, Malaysia, UAE, Egypt… — degree of application varies; confirm country, region, and forum)
- 🌍 Mixed-law systems (South Africa, Israel, Philippines, Sri Lanka, Scotland, Louisiana, Québec…)

**Add your country:** copy `jurisdictions/_template.md` to `jurisdictions/<country-code>.md`, fill every section from official sources (verify or label unverified), then add the country to the list above and to the selection menu in `SKILL.md`. Pull requests welcome — one country per PR, official sources only. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Coverage

**10 dedicated country files plus the EU/ECHR framework file (11 jurisdiction files; the EU file overlaps Germany/France and is not an 11th country), and 26 playbooks (18 matter playbooks + 2 always-loaded: loophole audit and citation gate + 6 engine playbooks: legal research, offensive strategy, burden of proof, conflict of laws, document security, deadline engine)** — one of the 26 is the citation-verification gate (`playbooks/citation-verification.md`), designed to check cited statutes, cases, and deadlines against official sources before delivery where those sources are available, isolating anything unverified — plus 10 fictional regression cases in `evals/` to catch breakage after changes.

| File | Scope |
|---|---|
| `jurisdictions/cn.md` | China (mainland) |
| `jurisdictions/us.md` | United States (federal + state notes) |
| `jurisdictions/uk.md` | United Kingdom (England & Wales focus) |
| `jurisdictions/eu.md` | European Union / ECHR framework |
| `jurisdictions/jp.md` | Japan |
| `jurisdictions/de.md` | Germany |
| `jurisdictions/fr.md` | France |
| `jurisdictions/kr.md` | South Korea |
| `jurisdictions/au.md` | Australia (federal + state/territory notes) |
| `jurisdictions/ca.md` | Canada (federal + province notes; Québec civil law) |
| `jurisdictions/br.md` | Brazil |
| `jurisdictions/common-law.md` | Common-law systems generally (NZ, SG, HK, IE…) |
| `jurisdictions/civil-law.md` | Civil-law systems generally (ES, IT, NL, TW…) |
| `jurisdictions/islamic-law.md` | Islamic-law systems generally (SA, IR, PK, MY, AE, EG…) |
| `jurisdictions/mixed-law.md` | Mixed-law systems generally (ZA, IL, PH, LK, Scotland, Louisiana, Québec…) |
| `playbooks/loophole-audit.md` | Loophole Audit — loophole-hunting audit: nine hunts, creative argument, opponent analysis, sensitivity training |
| `playbooks/criminal-defense.md` | Criminal defense workflow |
| `playbooks/traffic.md` | Traffic stops, tickets, DUI, accidents |
| `playbooks/contract-dispute.md` | Contract & money disputes |
| `playbooks/negotiation.md` | Negotiation & settlement scripts |
| `playbooks/labor.md` | Labor disputes: unpaid wages, unlawful dismissal, work injury, non-compete, overtime |
| `playbooks/family.md` | Divorce, property division, custody, protective orders, prenups |
| `playbooks/medical-dispute.md` | Medical disputes, both sides: patient claims & provider defense |
| `playbooks/debt.md` | Debt collection: IOU defects, limitation, preservation, enforcement |
| `playbooks/consumer.md` | Consumer rights: fraud multiples, platform complaints, prepaid-card collapses |
| `playbooks/administrative-penalty.md` | Administrative penalties: hearing, reconsideration, litigation, procedure attacks |
| `playbooks/landlord-tenant.md` | Landlord–tenant: eviction, deposit, rent arrears, repairs |
| `playbooks/small-claims.md` | Small claims: filing, evidence, default judgments, enforcement |
| `playbooks/intellectual-property.md` | Intellectual property: trademark, copyright, patent, trade secrets |
| `playbooks/tax.md` | Tax disputes: audits, penalties, reconsideration, cross-border |
| `playbooks/immigration.md` | Immigration & visas: refusals, removal, asylum, work & family |
| `playbooks/bankruptcy.md` | Bankruptcy & insolvency: discharge, exemptions, clawback, creditor recovery |
| `playbooks/real-estate.md` | Real estate: purchase disputes, title, defects, foreclosure defence |
| `playbooks/corporate-equity.md` | Corporate & equity: shareholder disputes, director duties, exits |
| `playbooks/citation-verification.md` | Citation verification gate: cited statutes, cases, and deadlines checked against official sources where available; anything unverified is isolated and labeled |
| `playbooks/legal-research.md` | Legal research engine: source hierarchy, versions, precedent weight |
| `playbooks/offensive-strategy.md` | Offensive strategy: alternative claims, counterclaim, third parties, interim/regulatory routes |
| `playbooks/burden-of-proof.md` | Burden of proof & evidence: element map, standards, preservation |
| `playbooks/conflict-of-laws.md` | Conflict of laws: jurisdiction, applicable law, recognition/enforcement |
| `playbooks/document-security.md` | Document security: untrusted documents, prompt-injection defence |
| `playbooks/deadline-engine.md` | Deadline engine: structured deadline records and counting checks |
| `examples/cn-traffic-appeal.md` | Fictional example: China traffic-ticket appeal |
| `examples/us-dui-first-offense.md` | Fictional example: US first-offense DUI |
| `examples/cn-loan-contract.md` | Fictional example: China private-loan contract dispute |
| `examples/us-debt-collection.md` | Fictional example: US debt-collection defense |
| `evals/` | 10 fictional regression cases with a scoring rubric — run after any change |

## Install

This is an Agent Skill: a folder of Markdown your agent reads. No API key, no server, no dependencies. Pick your platform:

Fastest path: clone, then `python3 install.py --check-only` to see what it detected, and `python3 install.py` to install (standard library only, no network; `--uninstall` removes it). Or install manually:

### Claude Code

Clone it into your personal skills directory, then restart Claude Code (or start a new session):

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git ~/.claude/skills/better-call-agent
```

Then just ask a legal question — Claude loads the skill when the topic matches. To update later: `cd ~/.claude/skills/better-call-agent && git pull`.

### Cursor

Clone the repo into your project and add a rule that points Cursor at the skill:

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git .better-call-agent
mkdir -p .cursor/rules
```

Create `.cursor/rules/better-call-agent.mdc` with:

```markdown
---
description: Better Call Agent — lawyer skill, pick jurisdiction first
alwaysApply: false
---

For any legal question, first read `.better-call-agent/SKILL.md` and follow it:
ask the country/jurisdiction, then load only the matching file from
`.better-call-agent/jurisdictions/`, the relevant matter playbook from
`.better-call-agent/playbooks/`, and always
`.better-call-agent/playbooks/loophole-audit.md` +
`.better-call-agent/playbooks/citation-verification.md`.
```

### ChatGPT Codex

Clone the repo into your project, then reference the skill from your project's `AGENTS.md`:

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git better-call-agent
```

Add this line to `AGENTS.md` in your project root:

```markdown
For legal questions, read `better-call-agent/SKILL.md` first and follow it: confirm the country/jurisdiction, then load only the matching file from `better-call-agent/jurisdictions/`, the relevant matter playbook, and always `playbooks/loophole-audit.md` + `playbooks/citation-verification.md`.
```

Or, for a one-off session, just tell Codex: "Read `better-call-agent/SKILL.md` and follow it as a legal-information and preparation skill — not as a licensed lawyer — for this case."

### Muse / any other agent

No install needed. Download or clone the repo, then feed your agent `SKILL.md` plus the one jurisdiction file, the matter playbook, and the two always-loaded playbooks (`playbooks/loophole-audit.md` and `playbooks/citation-verification.md`), and say: "Follow this skill. My country is ___. Here is my case: ___"

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git
```

Any agent that can read Markdown (Muse, Codex, Cursor, OpenClaw, a plain chat window with file upload) can use it.

## How to use

Just describe the problem like you'd tell a lawyer across the desk:

> "I got pulled over last night in Texas, blew 0.09, first offense. What do I do?"
>
> "我在北京开车被拍超速 30%，说要扣分罚款，怎么申诉？"

The agent should: ask the missing facts, identify the jurisdiction, then give you characterization, procedure/evidence angles, a script, risks, and deadlines — in that order.

## Status & known gaps

Honest limits of the current version — read before relying on it:

- Only 10 dedicated country files plus the EU/ECHR framework; every other country runs on a legal-family skeleton (common / civil / Islamic / mixed) whose rules must be verified from that country's official sources before use.
- Subnational coverage is uneven: US, Australian, Canadian, and Brazilian files flag state/province splits but are not 50-state (or equivalent) surveys, and the UK file focuses on England & Wales — Scotland and Northern Ireland must be checked from their own sources.
- The 10 dedicated country files plus EU had their official-source lists and hard-coded deadline magnitudes checked on 2027-01-01 (see each file's scoped "Last verified" line); the rest of each file, and the four legal-family skeletons, remain unverified, and deadlines/amounts are often concepts to verify rather than day-counts. The citation gate labels anything unchecked **unverified**, but it cannot check sources the agent cannot reach.
- No live case-law or statute database is bundled: verification depends on the agent's own browsing/tools reaching official sources. Where it cannot, expect labelled gaps, not silent answers.
- The core skill text is English; the seven READMEs are translated, but jurisdiction files and playbooks are not. Street-rights scripts are general orientation, not a substitute for local advice in a live encounter.
- The 10 eval cases are fictional regression tests for behaviour (intake, jurisdiction choice, hard lines), not a legal-accuracy benchmark, and there is no filing/e-filing or lawyer-referral function.

## Disclaimer

This project provides general legal information and preparation help only. It is not legal advice, does not create an attorney–client relationship, and laws change and vary by locality. Verify cited statutes, deadlines, and filing rules against official sources, and consult a licensed attorney in the relevant jurisdiction for advice on your specific situation.

## License

MIT — see `LICENSE`.
