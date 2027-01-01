# Playbook: Small Claims — filing, hearing, default, enforcement

Use with the chosen jurisdiction file. Small-claims limits, filing fees, service rules, and enforcement tools differ by country and often by state/province/city. Verify every number and deadline.

## Verify first

Deadlines, thresholds, amounts, and procedure in this playbook are concepts, not numbers to recite: verify each one against the current official text for the chosen country and region (sources in the jurisdiction file) before relying on it, and label anything you cannot verify **unverified**. Then run the citation gate below before delivery.

## Before filing: cost–benefit and settlement

1. Confirm the amount fits the local small-claims cap (concept: a low five-figure ceiling in many systems — verify) and the claim is inside the limitation period — verify.
2. Price it honestly: filing fee, service cost, your time, collectability of the defendant. A judgment against someone with no income or assets is paper, not money.
3. Send one clear written demand with a deadline first (many systems expect a pre-action attempt; it becomes Exhibit 1 either way), and offer mediation/settlement in writing — a certain partial payment now often beats a full judgment collected never.

## Filing and jurisdiction

1. **Right court:** usually where the defendant lives/does business or where the contract was performed — verify venue rules; wrong venue wastes the fee.
2. **Right parties:** exact legal names (individual vs company), correct entity, capacity to sue/be sued. Suing a trade name instead of the owner is a classic own-goal.
3. **Claim form:** who, what happened, legal basis in plain words, amount breakdown, interest/costs where allowed — verify interest rules.
4. **Service:** use a method that proves receipt (court service, process server, tracked mail where allowed) — bad service is the top cause of vacated judgments; verify acceptable methods.

## Evidence pack

- Contract/agreement, invoices, receipts, payment records (bank trail beats cash claims); communications exported with dates, never cropped, fabricated, altered, or backdated.
- Photos/video with metadata preserved; repair estimates and paid invoices for quantum.
- Witness list with what each person actually saw; hearsay dressed as eyewitness testimony destroys credibility.
- One-page chronology and an amount table that adds up. Judges reward arithmetic they can follow.

## Hearing presentation

1. Open in one sentence: "I claim [amount] because [contract/breach/loss]." Then chronology, documents in order, amount breakdown, order sought.
2. Answer questions directly; concede small points that are true. Credibility is the currency of a short hearing.
3. Bring copies for the court and the other side — verify copy requirements. Originals available, not surrendered without a receipt.

## Default judgments: causes and cures

- **How defaults happen:** defendant never served, served at a stale address, missed the response deadline (concept: weeks — verify), or ignored the claim hoping it would vanish.
- **Attacking a default (defendant):** show defective service or a genuine reason for missing the deadline plus a real defense on the merits; apply promptly to set aside/vacate — verify form and time limit. Delay kills these applications.
- **Protecting a default (claimant):** prove service meticulously, wait the full response period, file the default request with the ledger/affidavit the court requires — verify.
- Retrial/appeal concepts vary (fresh hearing vs narrow review) — verify which system you are in before promising either side anything.

## After winning: enforcement paths

1. Demand payment with the judgment attached and a short deadline; offer installments in writing.
2. Enforcement tools (availability varies — verify): wage/bank garnishment, seizure/sale of non-exempt property, liens, debtor examination to find assets.
3. Exemptions protect basic income/property; chasing exempt assets wastes fees — verify thresholds. Calendar judgment expiry/renewal (concept: years — verify).

## Scripts

- Pre-action demand: "You owe [amount] for [basis], due [date]. Pay by [deadline] or I will file in [court]. Supporting documents are attached; I am open to mediation."
- Hearing opener: "Your Honor, this is a claim for [amount]. The agreement is at page 1, the unpaid invoices at pages 2–3, and my chronology is one page."
- Settlement offer: "Pay [reduced amount] by [date] and I will discontinue with each side bearing its own costs. This offer is open until [date]."
- Set-aside application: "I was not served at my current address; I learned of the judgment on [date]. I have a defense: [one-line merits]. I apply promptly to set it aside."

## Document structures

- Claim: parties → facts in date order → basis → amount table → relief sought → evidence index. Defense/counterclaim: admit/deny each allegation → your facts → documents → amount.
- Enforcement request: judgment details → amount outstanding → debtor asset/income information → tool requested.

## Risk table

| Risk | Guardrail |
|---|---|
| Uncollectable defendant | Asset/income check before filing |
| Bad service | Provable method; keep the proof |
| Inflated amount table | Every line tied to a document |
| Missing response deadline | Calendar on receipt; apply fast to cure |
| Fabricated/altered evidence | Never — it converts a claim into a liability |

## Jurisdiction notes (concept only — verify all)

- **China:** small-amount procedure is a simplified track inside the civil courts for modest sums (cap varies by region/income level — verify), often one-instance final for qualifying cases; mediation is pushed hard before and during trial. Enforcement runs through court execution (asset inquiry, freezing, restrictions on high consumption for defaulters — verify current measures).
- **US:** small claims is state/county-level: caps, lawyer bans or limits, mediation requirements, and appeal rights (sometimes a fresh trial in a higher court) all vary — verify. Collecting is the claimant's job: garnishment and levy rules are state-specific.
- **UK:** the small claims track sits inside the county court (concept cap in the low five figures — verify), costs recovery is tightly limited, and mediation is actively encouraged/required in many cases — verify. Enforcement options include bailiffs, attachment of earnings, and charging orders — verify which fits the debtor.

## Loophole quick-check (run with `loophole-audit.md`)

- Service defects: most default judgments die on bad service — check before paying.
- Limitation & claim-splitting: stale or split claims get struck.
- Counterclaim leverage: a real counterclaim changes settlement math instantly.
- Costs caps: small-claims cost limits change who can afford to fight.
- Enforcement reality: exempt income/assets and instalment orders cap collection.

## Citation gate (mandatory before delivery)

Before delivering anything from this playbook, run `citation-verification.md`: log every statute, case, deadline, amount, and threshold you cite in the citation ledger, grade each green/yellow/red against the official source, isolate NOT_FOUND and red items so they carry no conclusion, label yellow items **unverified** with where to check, and sign off its pre-delivery checklist. No citation from this playbook leaves the desk unchecked.

## Checklist

### Intake questionnaire

- [ ] Amount fits the local small-claims cap and limitation period (verify current law for both)?
- [ ] Defendant's exact legal name and entity type, address for service, and collectability checked?
- [ ] Pre-action demand sent with a deadline and mediation/settlement offered in writing?
- [ ] Evidence pack complete: contract, invoices, payment trail, communications exported unedited?
- [ ] Amount table built line by line, each line tied to a document, interest/costs basis stated?
- [ ] Counterclaim risk assessed: what could the other side claim back, and for how much?

### Procedural red flags

- [ ] Bad service — stale address, unprovable method — the top cause of vacated default judgments.
- [ ] Wrong court/venue or trade name sued instead of the owner, wasting the filing fee.
- [ ] Response deadline missed by the defendant side, or default sought before the period fully ran.
- [ ] Claim split or inflated beyond the cap to dodge forum limits, inviting strike-out.
- [ ] Set-aside application delayed after learning of a default judgment (verify current law).
- [ ] Judgment chased against exempt income/assets while enforcement costs mount.

### Pre-delivery QA

- [ ] Citation gate run: ledger complete, green/yellow/red graded, NOT_FOUND/red isolated, yellow labelled unverified (`citation-verification.md`).

- [ ] Amount table foots exactly; interest and costs claimed only where the local rules allow them.
- [ ] Parties, venue, and cap checked against current local rules before filing, not assumed.
- [ ] Filing, service, response, hearing, and judgment-renewal dates calendared and labelled verify current law.
- [ ] Claim/defence signed, dated, served provably; copies for court and opponent prepared.
- [ ] Hard-line check: no cropped, altered, or backdated evidence; hearsay not dressed as eyewitness proof.
