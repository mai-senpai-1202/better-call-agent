# Playbook: Burden of proof — who must prove what, to what standard, with what evidence

Use with the chosen jurisdiction file and the matter playbook. Cases are usually lost on proof before they are lost on law: an element nobody owned, a standard nobody named, a document nobody authenticated. This playbook turns legal elements into an evidence plan and states, for every fact that matters, who must prove it, how convincingly, and what happens if they do not.

## Verify first

Deadlines, thresholds, amounts, and procedure in this playbook are concepts, not numbers to recite: verify each one against the current official text for the chosen country and region (sources in the jurisdiction file) before relying on it, and label anything you cannot verify **unverified**. Then run the citation gate below before delivery.

## Scope

- Allocating the burden of proof element by element for claims, defences, counterclaims, and procedural applications.
- Naming the applicable standard of proof as a concept of the governing system, verified locally, never imported from another jurisdiction.
- Mapping elements to facts to be proved to evidence, and grading that evidence for admissibility and weight.
- Handling electronic evidence, evidence controlled by the opponent, preservation, and loss or destruction of evidence.
- Presumptions and any reversal of the burden, only where an official source establishes them.
- Out of scope: assuming a burden allocation because it feels fair, or advising a client to withhold, alter, or destroy evidence.

## Inputs

- The claim, defence, or application broken into its legal elements, from the matter playbook and `legal-research.md`.
- Procedural posture and forum: trial, interim application, administrative decision, appeal — burden and standard can differ at each stage.
- Evidence inventory: documents, data, witnesses, experts, inspections, and admissions, with provenance for each item.
- Gaps list: elements with no evidence, evidence with no provenance, witnesses unavailable or hostile.
- Opponent-controlled material: what the other side holds, what disclosure or production routes exist locally, and what preservation steps are available (verify current law).
- Verified local rules on burden, standard, presumptions, and evidence, through the citation gate; unverified allocations stay conditional.

## Core principle

- Every element has an owner. If nobody is assigned to prove a fact the outcome depends on, that fact will be decided against the party who needed it.
- Burden and standard are different questions: who must prove it, and how convincingly. Answer both, separately, for every element.
- Evidence is graded, not counted. One authenticated contemporaneous document can outweigh a pile of unattributed copies.
- The time to discover a proof gap is at intake, while it can still be filled lawfully — not at the hearing.

## Workflow

### 1. Allocate the burden, element by element

- Start from the legal elements of each claim, defence, counterclaim, and application. For each element, record who bears the burden under the verified local rule.
- Distinguish the **legal (persuasive) burden** — who loses on that element if the decision-maker is left undecided — from the **evidential burden** — who must produce enough evidence on the point to keep it in play at a given stage. Verify how the local system uses these concepts; terminology varies.
- General starting points to verify locally, never to assume: the party asserting a fact usually proves it; a party relying on an exception, exemption, or affirmative defence usually proves that; procedural preconditions usually fall on the applicant.
- Record burden for threshold and procedural issues too: standing, jurisdiction, limitation, service, admissibility, and entitlement to interim relief each have an owner (verify current law).
- Where allocation is disputed or unclear in the sources, present both allocations, show how the outcome changes under each, and label the point unverified until an official source or licensed local advice resolves it.
- Revisit allocation after pleadings, disclosure, or admissions: an admitted fact may no longer need proof, and an amended claim moves the burden with it.

### 2. Name the standard of proof — concepts by type of proceeding

Standards are local concepts with local names and local content. Identify which concept governs, verify its formulation in the official source, and never transplant another system's label or threshold.

- **Civil merits standards** commonly take a "more likely than not" type formulation in some systems and a conviction-based formulation in others; verify the governing formulation and how courts express the degree of persuasion required.
- **Criminal standards** are materially higher and protect the accused; the prosecution burden and any defence evidential burden are defined locally and must be stated exactly as the official source states them.
- **Administrative and regulatory decisions** may apply their own standard, review intensity, or reasonableness test; verify whether the decision-maker must be satisfied of facts, or only act lawfully and rationally on the material.
- **Interim and procedural applications** often apply lower or different thresholds — a serious issue to be tried, a prima facie case, urgency, balance of convenience, or local equivalents. Verify the test for the specific application; do not borrow the trial standard.
- **Specific issues can carry their own standard** within one case — fraud, dishonesty, professional discipline, or penalty proceedings in some systems. Flag any element where the local rules raise or lower the standard, and verify before advising.
- **Standard in practice:** translate the concept into an evidence target — what quality, consistency, and corroboration the decision-maker will need — without inventing a percentage the local law does not state.

### 3. Build the element–fact–evidence map

One row per element. This table is the working core of the playbook and is kept current as evidence arrives.

| Element | Fact to be proved | Burden owner | Standard (verified concept) | Evidence in hand | Evidence still needed | Opponent's likely answer |
|---|---|---|---|---|---|---|
| [element] | [specific fact, not a conclusion] | [party] | [local formulation] | [item + provenance] | [gap + lawful route to fill] | [denial / alternative fact / admissibility challenge] |

Rules for the map:

- Facts, not conclusions: "the notice was received on a stated date" can be proved; "the other side acted in bad faith" is a conclusion built from facts that each need rows.
- Every row names its burden owner and standard; a row without an owner is a red flag, not a detail.
- Evidence entries carry provenance: source, date, custodian, and how authenticity will be shown.
- Gaps carry a lawful acquisition route and a deadline for obtaining them, labelled verify current law where a procedural time limit applies.
- The opponent's answer column is filled honestly; a map with no opposition is a fantasy map.

### 4. Grade evidence: authenticity, legality, relevance, weight

Assess every item on four axes and record the grade in the map:

- **Authenticity / truth of the item itself:** Is it what it purports to be? Original or copy, signed or unsigned, contemporaneous or reconstructed, metadata intact or stripped? Who can speak to it?
- **Legality of obtaining and using it:** Was it obtained lawfully, and does the local system admit unlawfully obtained evidence, exclude it, or weigh the breach? Verify; do not assume another system's exclusionary rule.
- **Relevance / connection to an element:** Which row of the map does it prove, and how directly? Evidence that proves no element is decoration; evidence that proves an element indirectly needs its inference chain stated.
- **Probative weight:** Consistency with other evidence, independence of the source, contemporaneity, completeness, and vulnerability in cross-examination or its local equivalent. Hearsay, opinion, and expert evidence each have local admissibility and weight rules — verify before building on them.
- **Admissions and agreed facts** are graded too: record exactly what was admitted, by whom, with what authority, and whether it can be withdrawn under local rules.

### 5. Electronic evidence

- Preserve native format and metadata where possible; a screenshot or printout is a derivative whose completeness and authenticity will be challenged.
- Record provenance for each electronic item: device or system, account, custodian, export method, date of capture, and any hash or audit trail the local practice recognises (verify current law and forum requirements).
- Messages, email, platform records, logs, location data, and recordings each raise distinct authenticity, completeness, and legality questions — including consent and interception rules for recordings. Verify before relying or advising creation.
- Present electronic evidence completely: selective excerpts that omit context damage credibility and may breach disclosure duties. Keep the full thread or dataset available.
- Anticipate the challenge: altered, fabricated, taken out of context, wrong account holder, clock or time-zone error. The map states how each challenge is answered.
- Never edit, backdate, or regenerate electronic records to improve them. A gap explained honestly is survivable; a fabricated record is not.

### 6. Evidence controlled by the opponent, preservation, and loss

- Identify material the opponent or a third party controls that proves or undermines an element, and map the lawful routes to it: disclosure/production duties, court or tribunal orders, regulator powers, freedom-of-information type routes where applicable — each verified locally.
- Act early on preservation: written preservation requests, sealing or copying where the system provides it, and interim measures where justified (see `offensive-strategy.md`). Record what was requested, when, and the response.
- Where evidence has been lost, destroyed, or withheld, establish the facts first: what existed, who controlled it, when the duty to preserve arose, and how it was lost. Only then assess local consequences.
- Consequences of spoliation or non-disclosure — adverse inferences, sanctions, costs, exclusion, or shifting of an evidential burden — exist only where the local rules provide them. Verify the specific consequence in an official source before asserting it to the client, the opponent, or the forum.
- The same duties bind the client: advise in writing to preserve everything relevant, including electronic data and unfavourable material, and record that advice.

### 7. Presumptions and reversed burden — official source or nothing

- A presumption, a deeming provision, or a reversal of the burden is a rule of law, not a rhetorical device. Each one relied on is traced to its official source, its triggering facts, whether it is rebuttable, and what evidence rebuts it.
- Distinguish legal presumptions from ordinary inferences: an inference is argument from proved facts and carries no automatic burden shift; label which is being used.
- Check the direction carefully: who benefits, who must produce rebuttal evidence, and whether the legal burden itself moves or only the evidential burden.
- Where no official source establishes the claimed presumption or reversal, it is removed from the conclusions and isolated as unverified; the element is then planned on the ordinary allocation.
- Opponent claims of a presumption or reversal get the same check; concede nothing that has not been read in the official text.

### 8. Consequences of failing to prove

State the consequence of non-proof for every row of the map, so the client sees the price of each gap:

- **Element not proved to the standard:** that claim, defence, or application fails on that element, however strong the rest of the case. Partial proof yields partial outcomes only where the local rules allow severable relief.
- **Evidential burden not discharged:** the point may be excluded from consideration, a submission of no case may succeed, or the decision-maker may decide on the opponent's evidence alone — verify the local mechanism.
- **Adverse inference exposure:** unexplained failure to produce evidence within a party's control may count against that party where local rules so provide; verify before asserting or fearing it.
- **Costs and credibility consequences:** pursuing unprovable elements, late evidence, or failed applications can carry costs and damage the provable parts of the case.
- **Settlement value:** unprovable elements are discounted to their real worth in negotiation; the map, not optimism, sets the number.
- **Appeal reality:** appellate forums usually work from the record made below; proof not adduced at the proper stage may be unfixable later (verify current law).

## Outputs

- **Burden allocation table:** every element, its owner, the legal vs evidential burden position, and the source for each allocation.
- **Standard note:** the governing standard concept for merits, interim, and any special issues, in the local formulation, with verification status.
- **Element–fact–evidence map:** the table above, current as of delivery, with gaps and lawful routes to fill them.
- **Evidence grades:** authenticity, legality, relevance, and weight for each material item, including electronic provenance.
- **Preservation and disclosure plan:** what the client must keep, what the opponent holds, what has been requested, and the next procedural step (verify current law).
- **Presumption register:** each presumption or burden reversal relied on, its official source, trigger, and rebuttal route — or an explicit statement that none is relied on.
- **Non-proof consequences:** what fails, what is discounted, and what it costs if each gap remains unfilled.
- **NOT_FOUND / unverified section:** isolated per `citation-verification.md`, carrying no conclusion.

## Failure handling

- **Burden allocation cannot be verified:** plan evidence to satisfy the heavier plausible allocation, present both allocations to the client, and label the point unverified with the source that would resolve it.
- **Key evidence does not exist:** say so plainly, reprice the claim or defence on the remaining rows, and consider alternative claims, settlement, or withdrawal of that element rather than bluffing.
- **Evidence exists but is inadmissible or unlawfully obtained:** verify the local consequence, do not build conclusions on it, and find a lawful substitute or disclose the gap.
- **Opponent withholds or destroys material:** document the preservation requests and the loss, then pursue only the consequences the verified local rules actually provide.
- **Client proposes altering, backdating, or withholding evidence:** decline, explain the exposure in plain terms, record the advice, and proceed only on a lawful evidence plan.
- **Standard misunderstood mid-case:** correct the map and the advice in writing as soon as the error is found; a silent correction leaves the client priced on the wrong risk.

## Loophole quick-check (run with `loophole-audit.md`)

- Owner gap: an element the outcome depends on with no party assigned to prove it.
- Standard gap: trial standard assumed for an interim application, or a foreign standard imported by label.
- Provenance gap: copies, screenshots, or excerpts with no authenticity route and no complete original.
- Control gap: decisive evidence held by the opponent with no preservation request or production route started.
- Presumption gap: a claimed presumption or burden reversal with no official source behind it.
- Inference gap: a conclusion row with none of its underlying facts mapped or proved.
- Preservation gap: client deleting, overwriting, or "tidying" records after the dispute arose.

## Citation gate (mandatory before delivery)

Before delivering anything from this playbook, run `citation-verification.md`: log every statute, case, deadline, amount, and threshold you cite in the citation ledger, grade each green/yellow/red against the official source, isolate NOT_FOUND and red items so they carry no conclusion, label yellow items **unverified** with where to check, and sign off its pre-delivery checklist. No citation from this playbook leaves the desk unchecked.

## Checklist

### Intake questionnaire

- [ ] Claim, defence, counterclaim, or application broken into legal elements, with forum and stage named?
- [ ] Evidence inventory taken with provenance: documents, data, witnesses, experts, admissions?
- [ ] Gaps identified: elements with no evidence, evidence with no authenticity route, unavailable witnesses?
- [ ] Opponent-controlled material identified, with preservation and production routes to verify?
- [ ] Client advised in writing to preserve all relevant material, including electronic data and unfavourable items?
- [ ] Any presumption or burden reversal the client assumes they benefit from, flagged for official-source checking?

### Procedural red flags

- [ ] Burden allocated by fairness or habit rather than a verified local rule.
- [ ] Standard of proof imported from another jurisdiction or another type of proceeding.
- [ ] Element–fact–evidence map rows stating conclusions instead of provable facts.
- [ ] Electronic evidence held only as screenshots or excerpts, metadata and full context discarded.
- [ ] Adverse inference, sanction, or burden shift asserted for lost evidence without a verified local rule.
- [ ] Presumption or reversed burden relied on with no official source, trigger, or rebuttal analysis.
- [ ] Client withholding, editing, or destroying material after preservation advice was given.

### Pre-delivery QA

- [ ] Citation gate run: ledger complete, green/yellow/red graded, NOT_FOUND/red isolated, yellow labelled unverified (`citation-verification.md`).
- [ ] Every element row names burden owner, standard concept, evidence in hand, gap, and opponent's answer.
- [ ] Evidence graded on authenticity, legality, relevance, and weight; electronic provenance recorded.
- [ ] Presumptions and any burden reversal traced to official sources, or removed and isolated as unverified.
- [ ] Preservation and disclosure plan current, with requests and responses documented.
- [ ] Consequences of non-proof stated per element, and settlement or filing advice priced on the map.
- [ ] No burden, standard, deadline, or consequence asserted that was not traced to a source in the ledger.
