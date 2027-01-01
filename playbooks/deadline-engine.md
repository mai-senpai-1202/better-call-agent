# Playbook: Deadline engine — structured limitation and procedural deadlines

Use with the chosen jurisdiction file and the matter playbook; in cross-border matters, run one register per forum under the `MULTI:` tag (see `conflict-of-laws.md`). A deadline is a computed result, not a remembered number. This playbook fixes the computation discipline; every period, counting rule, and adjustment comes from the current law of the specific forum — verify current law, always.

## Verify first

No period in this playbook is stated as a number of days, because no number is safe across jurisdictions, claim types, or amendments. Verify the period, its trigger, its counting method, and every adjustment against the current official text for the chosen forum (sources in the jurisdiction file) before computing, and label anything you cannot verify **unverified**. Then run the citation gate below before delivery.

## Scope

- Limitation periods, preclusive (forfeiture) periods, appeal and review windows, filing and service deadlines, response periods, cure periods, and contractual notice periods that carry legal consequences.
- Covers: structured recording, trigger identification, counting, suspension/interruption/extension analysis, holiday and weekend adjustment, service-based start rules, electronic filing cut-offs, time zones, dual computation, and near-expiry emergency handling.
- Out of scope: the substantive merits, and diary/reminder tooling choices. This playbook defines what must be recorded and verified; the calendar system that holds it is interchangeable.

## Inputs

- The act the deadline governs (file, serve, respond, appeal, pay, notify) and the consequence of missing it.
- The legal basis claimed for the period: instrument and provision, to be verified against the official text.
- The trigger event and its date, with primary evidence of that date (service proof, judgment date, discovery date, delivery record).
- The forum and its procedural rules on counting, holidays, service, and electronic filing.
- Everything that might stop, restart, or extend the clock: negotiations, mediation, partial payment, acknowledgment, incapacity, pending applications — as facts to test against the forum's rules, not as assumed effects.

## The structured deadline record (one per deadline, no exceptions)

Every deadline is recorded with all of the following fields. A blank field is a defect, not a detail; mark it **unverified** and say what would settle it.

| Field | What to record |
|---|---|
| Deadline (name / act governed) | The act required and the consequence of missing it |
| Jurisdiction / forum | Country, region, court or authority whose rules govern the computation |
| Legal basis | Instrument and provision relied on, with verification status against the official text |
| Trigger event + date | The event that starts the clock and its date, with the primary evidence for that date |
| Counting method | How the forum counts: inclusion/exclusion of the trigger day, clear days vs ordinary days, months/years computation (verify current law) |
| Calendar vs business days | Which unit the period uses, and whose business days (forum's, place of filing, place of service) |
| Exclusions | Days or periods the forum excludes from the count, if any (verify current law) |
| Suspension | Events that pause the clock, whether any applies here, and the paused interval |
| Interruption / restart | Events that restart the clock from zero, whether any occurred, and the new trigger date |
| Extension | Whether extension is available, who grants it, on what test, and whether it must be sought before expiry (verify current law) |
| Holiday adjustment | Weekend/public-holiday rule at expiry, using the correct locality's holiday calendar (verify current law) |
| Service | How service is effected and when it is deemed effective, if service starts or satisfies the period |
| Filing method | Paper, electronic portal, email where allowed; cut-off time and deemed-filing rule for each (verify current law) |
| Time zone | The time zone of the forum/filing system that controls the cut-off, and the local equivalent |
| Calculated date | The computed last day (and time, where a cut-off applies), showing the arithmetic |
| Official verification | Official source checked, version/date of text, access date, and who checked |
| Confidence | High / medium / low, with the specific uncertainty driving anything below high |

## Workflow

1. **Classify the period.** Limitation (typically a defence that may be waivable or extendable in some systems) vs preclusive/forfeiture period (typically extinguishes the right or power itself, often not extendable) vs ordinary procedural deadline (often extendable by the court) — classification drives everything downstream, and the labels do not map cleanly across systems. Verify current law for this period in this forum; never import another system's classification.
2. **Pin the trigger.** Identify the exact event the forum's rule uses: accrual, discovery/knowledge, service of the decision, publication, delivery, refusal, expiry of a prior period. Obtain primary evidence of the trigger date; a date asserted in correspondence is an assertion (see `document-security.md`).
3. **Service-based starts get special care.** Where time runs from service, establish the lawful service method, the deemed-service rule (when service counts as effective, which may differ from actual receipt), and proof of service. Defective service may mean the clock never started — or, in some systems, that it started anyway; verify current law before relying on either.
4. **Apply the counting method mechanically.** Trigger day in or out, clear days, calendar vs business days, exclusions, months/years arithmetic — each per the forum's rule, written into the record, arithmetic shown step by step. Do not count in your head and do not reuse another forum's method.
5. **Test suspension and interruption.** For each candidate event (negotiation, mediation, acknowledgment, part payment, incapacity, force majeure, pending related proceeding), check whether this forum's law gives it suspensive or interruptive effect for this type of period, what formalities it requires, and the exact interval or new trigger. Effects differ sharply between limitation and preclusive periods (verify current law).
6. **Adjust for holidays and weekends — locally.** If the last day falls on a weekend or public holiday, apply the forum's adjustment rule using the holiday calendar of the correct locality (court seat, place of filing, or place of service, as the rule specifies). Never assume a roll-forward; some systems roll back, some do not adjust, and electronic filing may abolish the adjustment entirely (verify current law).
7. **Fix the filing mechanics.** Confirm the accepted filing method, the daily cut-off, deemed-filing rules for after-hours or failed electronic submission, required copies/fees/formats, and the controlling time zone. Convert the cut-off into the client's and the filer's local time explicitly; a deadline met in one zone can be missed in another.
8. **Dual computation.** A second person, or a second independent method (manual count vs calculator vs court tool where offered), recomputes from the raw inputs — trigger evidence and legal basis, not from the first computation. Discrepancies are resolved against the official text before the date is relied on, and both computations are kept in the record.
9. **Set internal deadlines ahead of the legal one.** Diary an internal completion date with a buffer scaled to the consequence of missing and the filing mechanics' fragility; diary escalation points before expiry. The legal last day is a cliff edge, not a target.
10. **Record, verify, and revisit.** Complete every field of the structured record, attach the official-verification entry, grade confidence, and re-verify whenever the trigger evidence, procedural posture, or governing text changes.

## Near-expiry emergency handling

- **Stop and state the position plainly:** computed last day, confidence grade, what is unverified, and the consequence of missing. No false reassurance.
- **Protect first, perfect later:** where the forum allows protective filing, placeholder filing, or filing with later supplementation, use it before expiry rather than polishing past the deadline (verify current law on what a protective filing must contain to be effective).
- **Seek extension before expiry** where the rules require or favour it; an application made after expiry faces a different and usually harder test (verify current law).
- **Use the fastest lawful filing method** with proof of submission; keep the receipt, timestamp, and a complete copy of exactly what was filed.
- **If the deadline may already have passed:** do not concede it silently and do not fabricate compliance. Analyse relief-from-sanctions / restoration / equitable routes the forum offers, their tests and their own deadlines, and disclose the position to the client immediately (verify current law).
- **Post-incident:** record what happened, recompute every other deadline in the matter under dual computation, and fix the process failure, not just the date.

## Outputs

- Structured deadline record (all fields above) for every deadline in the matter, one per forum in cross-border matters.
- Shown arithmetic from trigger to calculated date, with the counting rule cited to its verified official source or labelled **unverified**.
- Dual-computation sign-off: second computation, by whom or by what method, discrepancies and their resolution.
- Diary entries: internal completion date, escalation points, legal last day with cut-off time and time zone.
- Emergency note where expiry is near or passed: position, protective steps taken, relief routes and their own deadlines.

## Failure handling

- **Legal basis unverifiable:** confidence is low, the date is labelled **unverified**, and planning uses the earliest plausible date until verification lands.
- **Trigger date disputed or unevidenced:** compute from each candidate trigger, diary the earliest resulting deadline, and pursue primary evidence urgently.
- **Dual computations disagree:** the earlier date governs until the official text resolves the discrepancy; record both.
- **Electronic filing fails near cut-off:** preserve error evidence and timestamps, use any fallback method the forum recognises, and apply promptly for relief with the failure documented (verify current law).
- **Holiday calendar or adjustment rule uncertain:** assume no adjustment in the client's favour; file by the unadjusted date.
- **Period classification uncertain (limitation vs preclusive):** assume the stricter consequences — no extension, no waiver, no suspension — until verified otherwise.

## Classification and clock mechanics — working notes

- Limitation vs preclusion is the first fork: whether expiry bars the remedy or extinguishes the right, whether the court raises it of its own motion, whether parties can agree to extend or waive it, and whether suspension/interruption doctrines apply at all (verify current law).
- Discovery-based accrual, long-stop periods, and minority/incapacity rules interact; a claim can be inside one clock and outside another. Record each clock separately.
- Contractual shortening or lengthening of periods is effective in some systems, restricted in others, and void for protected parties in others still (verify current law).
- Standstill agreements during negotiation must cover the right parties, claims, and forums, and must themselves be effective under each forum's law; an ineffective standstill is worse than none because it breeds false confidence.

## Service, filing, and time zones — working notes

- Deemed-service rules can start the clock before actual receipt (postal deeming, electronic-service deeming, service on an authorised agent or address for service) — verify current law and check the address/agent details are current.
- Electronic filing cut-offs, portal time zones, and deemed-filing rules for submissions after hours decide real cases; confirm them from the forum's current practice directions, not from habit.
- Where filing requires fees, copies, or specific formats, a non-compliant filing may not count as filed at all; verify current law on cure of defective filings and whether cure relates back.
- Cross-border filings add translation, legalisation, and local-agent requirements that consume days; build them into the internal deadline, not the legal one.

## Risk table

| Risk | Guardrail |
|---|---|
| Period recalled from memory or another jurisdiction | Verify current law against the official text; record source and access date |
| Trigger date taken from assertion, not evidence | Primary evidence of trigger; compute from earliest candidate until proven |
| Counting method imported from another forum | Forum's own method written into the record, arithmetic shown |
| Holiday roll-forward assumed | Local calendar + forum's adjustment rule verified; otherwise file unadjusted |
| Suspension/interruption assumed from negotiation | Test each event against this forum's law for this period type |
| Electronic cut-off / time zone missed | Cut-off and zone recorded and converted; proof of submission kept |
| Single computation, single point of failure | Dual computation from raw inputs; earlier date governs on disagreement |
| Deadline discovered already expired | Immediate disclosure, relief-route analysis, no fabricated compliance |

## Loophole quick-check (run with `loophole-audit.md`)

- Clock never started: defective service, unpublished decision, trigger event that has not legally occurred.
- Clock restarted: acknowledgment, part payment, or fresh accrual the other side has overlooked.
- Clock paused: statutory suspension, agreed standstill, incapacity, or pending mandatory pre-action step (verify current law).
- Wrong clock entirely: preclusive period treated as extendable limitation, or contractual period overriding the statutory one.
- Last day moved by the correct locality's holiday calendar — or not moved, where electronic filing abolished the adjustment.
- Deemed filing/service rule that makes a late-looking act timely, or a timely-looking act late.

## Citation gate (mandatory before delivery)

Before delivering anything from this playbook, run `citation-verification.md`: log every statute, rule, deadline, and threshold you cite in the citation ledger, grade each green/yellow/red against the official source, isolate NOT_FOUND and red items so they carry no conclusion, label yellow items **unverified** with where to check, and sign off its pre-delivery checklist. A computed date is a citation wearing a calendar; it does not leave the desk unchecked.

## Checklist

### Intake questionnaire

- [ ] Act governed and consequence of missing identified for every deadline in the matter?
- [ ] Forum fixed per deadline; cross-border matters split into one register per forum under the `MULTI:` tag?
- [ ] Legal basis identified for verification against the official text — no period taken from memory?
- [ ] Trigger event and date evidenced by primary material, not assertion?
- [ ] Candidate suspension/interruption events listed as facts to test (negotiation, payment, acknowledgment, incapacity)?
- [ ] Filing method, cut-off, time zone, and holiday locality identified for verification?

### Procedural red flags

- [ ] Period classified by habit (limitation vs preclusive) without verifying this forum's law.
- [ ] Counting method, business-day definition, or holiday adjustment imported from another jurisdiction.
- [ ] Service-based start computed from actual receipt instead of the deemed-service rule (verify current law).
- [ ] Standstill or negotiation assumed to pause the clock without checking effectiveness in this forum.
- [ ] Electronic filing assumed available up to midnight local time; cut-off and portal time zone unchecked.
- [ ] Single computation relied on; no second person or second method, arithmetic not shown.

### Pre-delivery QA

- [ ] Citation gate run: ledger complete, green/yellow/red graded, NOT_FOUND/red isolated, yellow labelled unverified (`citation-verification.md`).
- [ ] Every structured-record field completed or marked **unverified** with what would settle it.
- [ ] Arithmetic shown from trigger to calculated date; dual computation signed off, discrepancies resolved or earlier date adopted.
- [ ] Internal completion date and escalation points diarised ahead of the legal last day.
- [ ] Confidence graded honestly; low-confidence dates planned to the earliest plausible day.
- [ ] Hard-line check: no period, day-count, or adjustment stated from memory; every number verified or labelled **unverified**.
