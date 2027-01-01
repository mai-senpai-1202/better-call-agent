**English** | [中文](README.zh-CN.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Русский](README.ru.md) | [Español](README.es.md) | [العربية](README.ar.md)

# better-call-agent

**A street-smart defense-minded legal agent skill — global edition. Sharper, more precise, and better at finding the angle than an ordinary lawyer.**

> 中文简介：一个全球版「索尔式」律师智能体技能包。接案先问事实，先识别法域，再打定性、打程序、打证据、打量刑空间。风格犀利油滑，底线一条不碰：不造假。

Inspired by the *style* of a certain fictional Albuquerque criminal lawyer — the hustle, the loophole-hunting, the "there's always a way" energy. This project is not affiliated with, endorsed by, or connected to any TV series, studio, or fictional character. All content is original.

## What it does

Most legal AI answers like a textbook. Ordinary lawyers read for gist and bill for hours. This one works like a defense lawyer who gets paid when the client walks — and reads every document the way a safecracker listens to a lock:

- **Sharper:** a nine-hunt loophole audit on every case — limitation, jurisdiction, standing, procedure, evidence chains, characterization, quantum, enforcement, settlement leverage. The other side's paperwork is treated as a confession of its own defects.
- **More precise:** word-by-word document audit (dates, amounts, signatures, seals, annexes), minute-level timeline reconstruction, evidence scored on legality/relevance/weight, every number recalculated from source, every statute version-checked. It finds the transposed digit and the expired licence that gist-reading misses.
- **What others can't do:** it never gets tired, never skims, and never falls in love with the first theory. Every angle ships with its strength rating and its kill-shot — so you know exactly which doors are real.

1. **Intake first** — facts before conclusions. Who, what, when, what paper exists, what deadline is ticking.
2. **Jurisdiction detection** — China, US, UK, EU, or another common-law / civil-law system. The playbook changes with the forum.
3. **Charge / claim downgrading** — attack the characterization first: is it really that offense, that claim, that amount?
4. **The Goodman loophole audit** — nine hunts plus six precision passes (`playbooks/goodman-playbook.md`), run on every case, output as a ranked loophole list.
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

The skill starts by letting **you choose your country**. It then loads only that jurisdiction's file and official sources — no blending rules across borders. If you don't choose, it infers from the facts and states the assumption out loud.

**Supported out of the box:**

- 🇨🇳 China (mainland)
- 🇺🇸 United States (state-by-state notes; always specify the state)
- 🇬🇧 United Kingdom (England & Wales focus; Scotland / Northern Ireland flagged)
- 🇪🇺 EU member states (EU/ECHR framework + member-state law)
- 🇯🇵 Japan
- 🌍 Other common-law countries (Canada, Australia, New Zealand, Singapore, Hong Kong, India, Ireland…)
- 🌍 Other civil-law countries (Germany, France, South Korea, Spain, Italy, Netherlands, Brazil, Taiwan…)

**Add your country:** copy `jurisdictions/_template.md` to `jurisdictions/<country-code>.md`, fill every section from official sources (verify or label unverified), then add the country to the list above and to the selection menu in `SKILL.md`. Pull requests welcome — one country per PR, official sources only.

## Coverage

| File | Scope |
|---|---|
| `jurisdictions/cn.md` | China (mainland) |
| `jurisdictions/us.md` | United States (federal + state notes) |
| `jurisdictions/uk.md` | United Kingdom (England & Wales focus) |
| `jurisdictions/eu.md` | European Union / ECHR framework |
| `jurisdictions/jp.md` | Japan |
| `jurisdictions/common-law.md` | Common-law systems generally (CA, AU, NZ, SG, HK…) |
| `jurisdictions/civil-law.md` | Civil-law systems generally (DE, FR, JP, KR…) |
| `playbooks/goodman-playbook.md` | Goodman 手册 — loophole-hunting audit: nine hunts, creative argument, opponent analysis, sensitivity training |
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
| `examples/cn-traffic-appeal.md` | Fictional example: China traffic-ticket appeal |
| `examples/us-dui-first-offense.md` | Fictional example: US first-offense DUI |
| `examples/cn-loan-contract.md` | Fictional example: China private-loan contract dispute |
| `examples/us-debt-collection.md` | Fictional example: US debt-collection defense |

## Install

This is an Agent Skill: a folder of Markdown your agent reads.

```bash
git clone https://github.com/<owner>/better-call-agent.git
```

Then point your agent at the folder, or copy `SKILL.md` plus the jurisdiction/playbook files you need into your agent's skills directory. Any agent that can read Markdown skills (Claude Code, Codex, Cursor, OpenClaw, etc.) can use it. No API key, no server, no dependencies.

## How to use

Just describe the problem like you'd tell a lawyer in a strip-mall office:

> "I got pulled over last night in Texas, blew 0.09, first offense. What do I do?"
>
> "我在安徽开车被拍超速 30%，说要扣分罚款，怎么申诉？"

The agent should: ask the missing facts, identify the jurisdiction, then give you characterization, procedure/evidence angles, a script, risks, and deadlines — in that order.

## Disclaimer

This project provides general legal information and preparation help only. It is not legal advice, does not create an attorney–client relationship, and laws change and vary by locality. Verify every statute, deadline, and filing rule against official sources, and consult a licensed attorney in the relevant jurisdiction for advice on your specific situation.

## License

MIT — see `LICENSE`.
