# Playbook: Conflict of laws — cross-border jurisdiction, governing law, and enforcement

Use with every jurisdiction file the matter touches, tagged `MULTI: <tag> + <tag>` (see below). Private international law is not one subject with local accents: each forum applies its own conflict rules, its own mandatory norms, and its own recognition regime. Analyse each forum separately, and never transplant one country's rule into another country's analysis.

## Verify first

Jurisdiction bases, choice-of-law rules, service and evidence channels, recognition conditions, and every period or threshold in this playbook are concepts, not numbers to recite: verify each one against the current official text for each forum involved (sources in the jurisdiction files) before relying on it, and label anything you cannot verify **unverified**. Treaty participation, reservations, and declarations change — check the current status for each state involved, not a textbook list. Then run the citation gate below before delivery.

## Scope

- Cross-border civil and commercial matters where more than one legal system is in play: parties, performance, assets, harm, or evidence in different places.
- Covers: adjudicatory jurisdiction, applicable (governing) law, overriding mandatory rules and public policy, cross-border service and evidence-taking, recognition and enforcement of foreign judgments, arbitration clauses and their interaction with courts, and parallel proceedings.
- Out of scope: the substantive merits under any one governing law (use the matter playbook for that law), tax and sanctions advice, and immigration status (use `immigration.md`). Where those intersect, flag and hand off, do not improvise.

## Inputs

- Party map: each party's domicile, residence, place of incorporation, principal place of business, and where its assets sit (verify how each forum defines these connecting factors — they are not interchangeable).
- Transaction / event map: where the contract was made and performed, where the harm occurred and was felt, where property is located, where witnesses and documents are.
- Every forum-selection, governing-law, and arbitration clause in the documents, quoted verbatim, plus any standard-terms battle (whose terms, which version, how incorporated).
- Procedural posture: anything already filed, served, decided, or time-barred anywhere; any interim measures in force.
- Enforcement target: where a judgment or award would actually need to bite — assets, bank accounts, receivables, shares.

## Workflow

1. **Tag and split.** Write the `MULTI: <tag> + <tag>` line naming every forum realistically in play. Open a separate analysis column per forum. A conclusion reached under one forum's conflict rules is never copied into another column without re-deriving it there.
2. **Jurisdiction, forum by forum.** For each candidate court, test its own jurisdictional bases (defendant's domicile, place of performance, place of the tort, branch activity, property, consent/submission, and any special heads for consumers, employees, insurance, or exclusive subject matter — verify current law per forum). Note who can object, by when, and what appearing to defend does to the objection (verify current law).
3. **Governing law, issue by issue.** Characterise each issue (contract, tort, property, capacity, form, procedure) under the forum's characterisation rules, then apply that forum's choice-of-law rule for that category. Different issues in one case may take different governing laws. Check party autonomy limits: who may choose, for which issues, in what form, and whether a later change of choice is allowed (verify current law).
4. **Mandatory rules and public policy.** Separately list (a) overriding mandatory provisions of the forum that apply regardless of the governing law, (b) mandatory rules of another closely connected state that the forum may or must give effect to, and (c) the forum's public-policy (ordre public) reservation against a foreign rule or a foreign judgment. These are three different tools; do not merge them. Their thresholds are high and fact-specific — verify current law, never assume.
5. **Procedure is usually the forum's own.** Limitation, evidence admissibility, burden and standard of proof, and interim relief may be classified as procedural (forum law) or substantive (governing law) differently by different forums — characterise explicitly instead of assuming. Run every deadline through `deadline-engine.md` under the correct forum's counting rules.
6. **Service across borders.** Identify the lawful channel for the destination state (treaty channel, consular channel, local agent, court-ordered alternative service — verify current law and the destination's objections/declarations). Informal delivery that the destination state prohibits can poison the judgment at the recognition stage. Record proof of service in the form each relevant forum requires.
7. **Evidence across borders.** Witnesses, documents, inspections, and expert evidence located abroad may need a treaty request, letters rogatory, or local court assistance; compulsion powers rarely travel. Check data-protection, secrecy, and blocking-statute constraints before moving documents across a border (verify current law). Plan translations and legalisation/apostille early (verify current law).
8. **Arbitration clause triage.** Read the clause exactly: seat, institution or ad hoc, scope ("arising under" vs "in connection with" breadth), carve-outs, multi-tier preconditions, governing law of the arbitration agreement itself, and non-signatories. Then test, per forum: will this court stay or refer to arbitration, will it grant interim measures in support, and where will the award be enforced? A clause valid at the seat may still fail elsewhere (verify current law).
9. **Parallel proceedings.** Map every pending or threatened proceeding on the same or related cause of action. Assess lis pendens / first-seised rules, forum non conveniens discretion where it exists, anti-suit injunctions where available, and the risk of irreconcilable judgments destroying enforceability (verify current law per forum). Decide deliberately: race, stay, consolidate, or settle the forum fight first.
10. **Recognition and enforcement, backwards from assets.** Start from where the money or property is. For that enforcement forum, test: treaty or statutory regime or common-law route, finality required, jurisdiction of the rendering court as the enforcement forum sees it, due-process/service defences, public-policy defence, fraud defence, and any reciprocity requirement (verify current law). A win in a forum whose judgment cannot reach the assets is a paper win.
11. **Forum strategy synthesis.** Compare candidate forums on jurisdiction strength, governing law outcome, mandatory-rule exposure, speed, cost, interim relief, evidence access, confidentiality, and enforceability of the end product. Present the comparison per forum; recommend with reasons and residual risks.

## Outputs

- `MULTI:` tag line plus a per-forum analysis table (jurisdiction / governing law by issue / mandatory rules / service route / evidence route / end-product enforceability).
- Clause audit: verbatim forum, governing-law, and arbitration clauses with validity and scope assessment per forum.
- Parallel-proceedings map and a stated posture for each proceeding (proceed, seek stay, defend jurisdiction, settle).
- Enforcement memo written backwards from the asset map, with each recognition condition marked verified or **unverified**.
- Deadline register entries handed to `deadline-engine.md`, one per forum, never merged.

## Failure handling

- **Forum law unverifiable:** label the whole column **unverified**, state what official source would settle it, and do not let that column carry a recommendation.
- **Clause ambiguous or battle of forms unresolved:** present both readings and their forum consequences; do not pick the convenient one silently.
- **Service channel blocked or objected to:** stop, do not improvise informal service; escalate to a lawful alternative and re-check recognition consequences before serving.
- **Parallel proceedings already irreconcilable:** say so plainly, protect limitation in each forum, and prioritise the proceeding that controls the assets.
- **Arbitration clause may be inoperative or incapable of being performed:** flag the specific defect, keep court deadlines protected in parallel, and verify current law at the seat and the likely enforcement forum.

## Jurisdiction and applicable law — working notes

- Domicile, habitual residence, nationality, and incorporation are different connecting factors with different tests in different systems; identify which factor each rule actually uses.
- Exclusive jurisdiction heads (for example over certain property, company, or registered-rights matters, where they exist) can override party choice — check for them before honouring a forum clause (verify current law).
- Weaker-party protections (consumer, employee, insured, where recognised) may invalidate forum and governing-law choices that would be fine between businesses — verify current law.
- Renvoi: whether the forum's reference to a foreign law includes that system's conflict rules is a per-forum, per-category question — state the position taken and verify current law.
- Foreign law is proved differently across systems (as fact through experts, or as law the court ascertains); budget for expert proof and certified translations where required (verify current law).

## Mandatory rules and public policy — working notes

- Overriding mandatory rules apply because the enacting state insists, not because the parties chose that law; identify the rule's own claimed scope before applying it.
- Public policy is a shield against a foreign rule or judgment, not a sword to import the forum's whole substantive law; plead the specific fundamental principle offended.
- Sanctions, export controls, anti-corruption, competition, and data-protection regimes frequently claim overriding application — screen for them even in an ordinary contract dispute (verify current law).

## Service, evidence, and judgments — working notes

- Keep a service log: channel used, date, address, person served, documents served, language, and proof obtained. Recognition fights are won and lost on this log.
- A default judgment travels badly: enforcement forums scrutinise whether the defendant had proper notice and a real opportunity to defend (verify current law).
- Interim measures (freezing, preservation, anti-dissipation) are territorial in effect; obtain them where the assets or evidence are, and check whether a foreign interim order is recognisable at all (verify current law).
- Partial enforcement, severance of unenforceable parts, and conversion of currency/interest follow the enforcement forum's rules — verify current law before promising a recoverable figure.

## Arbitration and parallel litigation — working notes

- Separability and competence-competence mean a challenge to the main contract does not automatically kill the clause, and the tribunal may rule on its own jurisdiction first — but court control at the seat and at enforcement remains (verify current law).
- Non-signatories (affiliates, assignees, guarantors, successors) are bound only under specific doctrines that differ by system — never assume group-of-companies or estoppel travels.
- Anti-suit relief, where available, is discretionary and comity-sensitive; seeking it in the wrong forum can provoke retaliatory orders. Verify current law and weigh the escalation.
- Settlement of the forum fight (agreed forum, agreed governing law, standstill on limitation) is often worth more than winning it; draft standstills to cover every forum's clock.

## Risk table

| Risk | Guardrail |
|---|---|
| One country's rule pasted into another's analysis | Separate column per forum under the `MULTI:` tag; re-derive, never copy |
| Forum clause honoured despite exclusive jurisdiction or weaker-party protection | Check exclusive heads and protected-party rules first (verify current law) |
| Judgment unenforceable where the assets are | Work backwards from the asset map before choosing where to sue |
| Service valid at home, prohibited at destination | Use a lawful channel for the destination state; log proof for recognition |
| Arbitration clause assumed to bind everyone | Test scope, seat, non-signatories, and enforcement forum separately |
| Parallel suits produce irreconcilable judgments | Map all proceedings early; race/stay/settle deliberately |
| Limitation missed in the forum that matters | Per-forum deadline register via `deadline-engine.md` |

## Loophole quick-check (run with `loophole-audit.md`)

- Jurisdiction objection waived by an unguarded appearance or a missed objection deadline (verify current law).
- Governing-law clause that chooses a law but not the forum, or vice versa — the gap is where cases are lost.
- Mandatory rule of the place of performance making performance unlawful there, whatever the governing law says.
- Public-policy or due-process defence waiting at the enforcement forum, invisible from the rendering forum.
- Arbitration clause with a defective seat, institution, or precondition that a court may hold inoperative.
- First-seised advantage in a slow forum blocking the natural forum (where first-seised rules apply — verify current law).

## Citation gate (mandatory before delivery)

Before delivering anything from this playbook, run `citation-verification.md`: log every statute, treaty provision, case, deadline, amount, and threshold you cite in the citation ledger, grade each green/yellow/red against the official source for the correct forum, isolate NOT_FOUND and red items so they carry no conclusion, label yellow items **unverified** with where to check, and sign off its pre-delivery checklist. A citation verified for one forum is not verified for another. No citation from this playbook leaves the desk unchecked.

## Checklist

### Intake questionnaire

- [ ] `MULTI:` tag written, naming every forum realistically in play, with a separate analysis column per forum?
- [ ] Party map complete: domicile/residence/incorporation and asset locations, using each forum's own definitions?
- [ ] Forum-selection, governing-law, and arbitration clauses quoted verbatim, including standard-terms battle?
- [ ] Anything already filed, served, decided, or time-barred in any forum; interim measures in force?
- [ ] Enforcement target identified: where must the judgment or award actually bite?
- [ ] Witnesses, documents, and property located by country, with language and legalisation needs noted?

### Procedural red flags

- [ ] Analysis copies one forum's conflict rule into another forum's column without re-deriving it.
- [ ] Forum clause assumed effective despite possible exclusive jurisdiction or weaker-party protection.
- [ ] Service planned through a channel the destination state objects to, or with no recognition-grade proof.
- [ ] Arbitration clause assumed to bind non-signatories, or seat/institution/preconditions never tested.
- [ ] Parallel proceedings unmapped; risk of irreconcilable judgments unaddressed.
- [ ] Limitation treated as one global clock instead of a per-forum register (verify current law).

### Pre-delivery QA

- [ ] Citation gate run per forum: ledger complete, green/yellow/red graded, NOT_FOUND/red isolated, yellow labelled unverified (`citation-verification.md`).
- [ ] Every period, threshold, and treaty status marked verify current law or labelled **unverified** — no number recited from memory.
- [ ] Per-forum table complete: jurisdiction, governing law by issue, mandatory rules, service, evidence, enforceability.
- [ ] Recommendation states which forum, why, and the residual risks in the forums not chosen.
- [ ] Deadlines handed to `deadline-engine.md` as separate per-forum entries with trigger events.
- [ ] Hard-line check: no rule of one country presented as the rule of another; no outcome promised.
