# Playbook: Contract & money disputes

Use with the chosen jurisdiction file. Civil law rewards the party with the better paper trail.

> **Verify first:** statutes, deadlines, amounts, and procedure in this playbook are a working frame, not current law. Check every cited rule against the chosen jurisdiction's current official text before relying on it; label anything unchecked **unverified** and never state another jurisdiction's number as local law.

## Intake

- The contract: signed copy, amendments, standard terms, order confirmations, chat/email trail. If it's oral, reconstruct from messages, payments, and performance.
- Performance map: who promised what, who delivered what, dates, defects noticed and when complained about (late complaint kills quality claims).
- Money map: amounts paid, owing, withheld; invoices; set-off candidates.
- Clauses that decide fights: governing law, jurisdiction/arbitration, limitation of liability, penalty/liquidated damages, termination, notice requirements, entire-agreement.
- Counterparty solvency: winning against an empty shell is a hobby, not a strategy. Asset/company checks where lawful.

## Attack order

1. **Formation:** was there agreement, authority, capacity? Standard terms properly incorporated? Consumer-protection overrides?
2. **Interpretation:** text, context, course of dealing, contra proferentem where it applies.
3. **Breach & causation:** who breached first, materiality, cure notices, mitigation duty and what was actually done.
4. **Remedies math:** expectation vs reliance, penalty-clause enforceability/reduction, interest, currency, tax treatment.
5. **Defences:** limitation/prescription, waiver/estoppel, set-off, illegality, force majeure/hardship clauses.
6. **Forum & enforcement:** court vs arbitration vs small claims; interim measures (asset preservation orders where available); enforcement against real assets.

## Negotiation ladder

1. Without-prejudice / settlement-privilege letter with a number and a deadline (know your jurisdiction's privilege rules before labeling).
2. Structured offer: principal, interest, costs, payment schedule with default acceleration, confidentiality/non-disparagement trade-offs.
3. Mediation where courts expect it or clauses require it — refusal can cost costs.
4. Formal claim with costs consequences for unreasonable refusal (Part 36 / Calderbank-style offers where they exist).

## Scripts

- Opening: "We want this resolved without proceedings. Our position is [X] because [documents]. We propose [number/structure] if agreed by [date]."
- Pushback: "Your letter doesn't address [clause/document]. Send the records you rely on and we'll respond item by item."
- Payment chase: "Invoice [n] is [x] days overdue. Pay by [date] or we will [suspend/claim/interest per clause] without further notice."
- Never: threats you won't execute, admissions in open correspondence, part-payments marked in ways that concede the balance.

## Document structures

- Letter before claim: parties → contract → breach facts → loss calculation → remedy + deadline → ADR position → documents enclosed → signature/date line + service method (hand delivery with receipt / registered mail / court e-service — keep proof).
- Defence outline: admissions/denials → formation/interpretation defences → limitation → set-off/counterclaim → evidence list → signature/date line + service method (hand delivery with receipt / registered mail / court e-service — keep proof).
- Settlement agreement: recitals → payment terms → releases (scope!) → confidentiality → default → governing law/forum → signature/date line + service method (hand delivery with receipt / registered mail / court e-service — keep proof).

## Risk table

| Risk | Guardrail |
|---|---|
| Limitation expiry | Compute and calendar at intake |
| Winning, not collecting | Solvency/asset check before suing |
| Costs shifting | Model loser-pays exposure before refusing offers |
| Privilege mistakes | Label settlement letters correctly per local rules |
| Oral side-deals | Confirm every agreement in writing same day |

## Loophole quick-check (run with `loophole-audit.md`)

- Incorporation: was the harsh clause (arbitration, penalty, jurisdiction) ever validly brought to attention?
- Annexes & versions: missing/unsigned annexes and swapped price schedules unravel their number.
- Limitation & acknowledgment: partial payment or written admission may restart — or its absence may kill — the claim.
- Penalty reduction: liquidated damages grossly above actual loss get cut in many systems.
- Set-off & counterclaim: their own breach, priced, often settles the case.

## Citation gate (mandatory before delivery)

Before delivering anything from this playbook, run `citation-verification.md`: log every statute, case, deadline, amount, and threshold you cite in the citation ledger, grade each green/yellow/red against the official source, isolate NOT_FOUND and red items so they carry no conclusion, label yellow items **unverified** with where to check, and sign off its pre-delivery checklist. No citation from this playbook leaves the desk unchecked.

## Checklist

### Intake questionnaire

- [ ] Signed contract, amendments, standard terms, and annexes — which version governs, and is any annex missing?
- [ ] Performance map: who promised what, who delivered what, and when were defects first complained of?
- [ ] Money map: paid, owing, withheld, invoiced — and any set-off or counterclaim candidates?
- [ ] Deciding clauses: forum/arbitration, liability cap, penalty, termination, notice, entire-agreement?
- [ ] Is the counterparty solvent and asset-holding, or would judgment be uncollectable?
- [ ] Any oral side-deal, part payment, or written acknowledgment affecting limitation (verify current law)?

### Procedural red flags

- [ ] Harsh clause (arbitration, penalty, jurisdiction) never validly incorporated or brought to attention.
- [ ] Cure/termination notice sent to the wrong address, in the wrong form, or before the cure window ran.
- [ ] Limitation computed from the wrong accrual date, or interruption events assumed without documents.
- [ ] Settlement letter mislabelled for privilege, turning a protected offer into an open admission.
- [ ] Penalty/liquidated damages grossly above actual loss, unchallenged on enforceability or reduction.
- [ ] Claim filed in court despite a binding arbitration or mandatory mediation step (verify current law).

### Pre-delivery QA

- [ ] Citation gate run: ledger complete, green/yellow/red graded, NOT_FOUND/red isolated, yellow labelled unverified (`citation-verification.md`).

- [ ] Every clause cited checked against the signed version actually held, annexes included.
- [ ] Loss, interest, and set-off figures recomputed from invoices and payment records, currency stated.
- [ ] Limitation and any contractual notice/cure deadlines calendared, labelled verify current law.
- [ ] Letter/claim signed, dated, and served by a provable method; proof of service filed.
- [ ] Hard-line check: no threat that will not be executed, no admission in open correspondence.
