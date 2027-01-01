# Playbook: Traffic — stops, tickets, DUI, accidents

Use with the chosen jurisdiction file. Traffic law is intensely local: limits, points, bans, and procedures differ by country and often by state/province/city. Verify every number.

## Verify first

Deadlines, thresholds, amounts, and procedure in this playbook are concepts, not numbers to recite: verify each one against the current official text for the chosen country and region (sources in the jurisdiction file) before relying on it, and label anything you cannot verify **unverified**. Then run the citation gate below before delivery.

## At the stop

1. Pull over safely, hands visible, documents ready. Polite and boring wins roadside encounters.
2. **Jurisdiction first:** answer identity/document demands as local law requires (in many places producing licence/registration/ID on a lawful stop is compulsory — refusing can itself be an offence). Only where the jurisdiction file confirms refusal/silence rights, add: "I don't consent to searches. Am I free to leave?" In China there is no general right to silence: cooperate, answer truthfully, record objections for the written procedure — do not recite a US-style script (see Scripts).
3. DUI/DWI stops: know your jurisdiction's testing regime *before* you need it — roadside screening vs evidential test, refusal consequences (often worse than failing), right to counsel timing. Never improvise this at midnight.
4. Note: officer, location, stated reason for the stop, road/weather/lighting, exact words. Dashcam saved, not edited.

## Ticket / fine analysis

- **Measurement attack:** device type, calibration/maintenance records, operator training, measurement distance/angle, signage and limit validity for that stretch, temporary-limit paperwork.
- **Identity attack:** camera tickets — driver identification rules, registered-owner liability vs driver liability, nomination procedures and deadlines.
- **Procedure attack:** notice served late, wrong particulars, missing mandatory information, limitation period for prosecution.
- **Mitigation:** clean record, emergency facts, speedometer defect evidence, course/diversion eligibility (speed-awareness-type schemes where offered).
- **Points/ban math:** current points, totting-up thresholds, hardship arguments where the system allows them (exceptional hardship, special reasons — jurisdiction-specific, evidence-heavy).

## DUI / drink-drug driving

- Timeline reconstruction: drinking, food, last drink, stop time, test time — rising vs falling alcohol curve.
- Procedure audit: observation period, mouth alcohol, device calibration logs, operator certification, blood/urine option compliance, medical conditions (reflux, diabetes, medication).
- Refusal cases: was the requirement lawful, was the warning given correctly, was there a reasonable excuse (medical evidence)?
- Sentencing: early plea credit, course completion for ban reduction where available, interlock programs, employment impact documented.

## Accidents

1. Safety, emergency services, then evidence: photos of positions/damage/plates/signage, dashcam preserved, witnesses' contacts, police report number.
2. No fault admissions at the scene beyond factual exchange required by law. "I'm sorry this happened" is human; "it was my fault" is evidence.
3. Insurance notification within policy deadlines; recorded statements only after preparation.
4. Injury claims: medical records from day one, symptom diary, expenses file; limitation periods calendared.
5. Fault apportionment: diagrams, signal timing, dashcam/telematics, reconstruction experts where stakes justify.
6. Hit-and-run / uninsured other party: police report promptly, compensation funds/schemes where they exist.

## Scripts

- Roadside (**jurisdiction-dependent — check the jurisdiction file's Street rights section first**): where silence/refusal rights exist: "Here's my licence and registration. I don't consent to searches. Am I being detained, or am I free to leave?" Where they do not — e.g. China, which has no general right to silence and requires truthful answers to police questioning — do **not** recite that script: produce documents, answer truthfully, note the officer/reason, and reserve objections for the written procedure.
- Ticket dispute letter: "I dispute liability because [measurement/procedure/identity ground]. Please disclose [calibration record / photographs / device logs] and confirm the limitation date."
- Insurer: "Send questions in writing. Liability is not admitted. Here's the claim reference and the documents requested."
- Other driver: exchange required details, photograph everything, debate nothing.

## Document structures

- Appeal/representation against ticket: identification → ground (fact/measurement/procedure) → evidence requested → remedy sought → signature/date line + service method (hand delivery with receipt / registered mail / court e-service — keep proof).
- Hardship submission: ban impact on dependents/employer/medical needs with documents → why alternatives fail → proposed outcome → signature/date line + service method (hand delivery with receipt / registered mail / court e-service — keep proof).
- Accident claim summary: chronology → liability analysis → injuries/treatment → losses itemized → offer sought → signature/date line + service method (hand delivery with receipt / registered mail / court e-service — keep proof).

## Risk table

| Risk | Guardrail |
|---|---|
| Refusing a test blindly | Know refusal penalties in advance |
| Paying a ticket = admitting | Check points/record effect before paying |
| Dashcam overwritten | Save/export promptly (practical guidance: within 24 hours — not a statutory deadline) |
| Insurer recorded statement unprepared | Written questions, prepared answers |
| Nomination deadlines (camera tickets) | Calendar on receipt |

## Loophole quick-check (run with `loophole-audit.md`)

- Device calibration & operator certification records: expired paper, dead reading.
- Observation/operator procedure: skipped steps (observation period, signage, road markings) may invalidate the ticket — verify which defects are fatal in current local law.
- Camera-ticket nomination & service deadlines: defective service may defeat default liability — verify service rules and cure provisions.
- Speed margin & measurement tolerance: recount against the threshold that triggers points/ban.
- Paying = admitting in many systems: check points/record effect before any payment.

## Citation gate (mandatory before delivery)

Before delivering anything from this playbook, run `citation-verification.md`: log every statute, case, deadline, amount, and threshold you cite in the citation ledger, grade each green/yellow/red against the official source, isolate NOT_FOUND and red items so they carry no conclusion, label yellow items **unverified** with where to check, and sign off its pre-delivery checklist. No citation from this playbook leaves the desk unchecked.

## Checklist

### Intake questionnaire

- [ ] Ticket, DUI, or accident — and what document was served, when, and on whom (driver or owner)?
- [ ] Stop facts noted: officer, location, stated reason, road/weather/lighting, exact words, dashcam saved?
- [ ] Measurement basis: device type, signage/limit validity, camera identification and nomination position?
- [ ] DUI timeline: drinking, food, last drink, stop time, test time, medical conditions or medication?
- [ ] Current points/record and what paying would admit — points, ban, insurance, employment effects?
- [ ] Accident file: photos, witnesses, police report number, insurer notified within policy deadline?

### Procedural red flags

- [ ] Calibration, maintenance, or operator-certification records expired or never disclosed.
- [ ] Observation period, mouth-alcohol, or blood/urine option procedure skipped in testing (verify current law).
- [ ] Camera-ticket nomination or service deadline missed, creating default owner liability.
- [ ] Notice served late, wrong particulars, or prosecution limitation expired unexamined.
- [ ] Test refusal made blind, without knowing refusal penalties may exceed failing (verify current law).
- [ ] Fault admitted at the scene or in an unprepared recorded insurer statement.

### Pre-delivery QA

- [ ] Jurisdiction applicability checked: every script line (especially silence/refusal) matches the chosen jurisdiction\'s Street rights section — no imported silence script where no such right exists.

- [ ] Citation gate run: ledger complete, green/yellow/red graded, NOT_FOUND/red isolated, yellow labelled unverified (`citation-verification.md`).

- [ ] Speed/alcohol figures recounted against the threshold that triggers points or ban, margin checked.
- [ ] Points and ban arithmetic recomputed from the current record, hardship evidence documented.
- [ ] Nomination, representation, appeal, and insurance deadlines calendared, labelled verify current law.
- [ ] Appeal/representation signed, dated, served provably; disclosure requests listed and tracked.
- [ ] Hard-line check: dashcam preserved unedited, no false driver nomination, no invented excuse.
