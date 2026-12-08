# Survivors

Brain: Cursor built-in model. Backend: none. Spend: $0. No API key used.

Verification status for every row below: **not_run**. These rows passed the 10 payer-first gates in `idea_gen/evaluator.py`. They are **gate-passing only**, not verified. No patent registry, no sourced unit-economics check, no prepay test.

Up to par still requires, separately, genuine novelty and economic value. A `novelty_flag` is this model's caution, not a registry result. A flagged row can pass the gates and still fail up-to-par.

AutoTRIZ cell used for session 4: improving index 4, worsening index 31, principles from `data/triz_matrix.json`: [15, 19, 20] (P15 Dynamics, P19 Periodic action, P20 Continuity of useful action). No principle id was invented.

DPP shortlist k=10 qVS=28.831. Top-k by gate score qVS=20.811. Embeddings are `embedding_from_text` dim 16. Tournament judge is the local stub.

## Household-goods broker complaint evidence seat

- verification: not_run (gate-passing only, not verified)
- payer: FMCSA-licensed household-goods brokers under 20 office staff
- decision: assemble the signed estimate and inventory the carrier lost before FMCSA revokes broker authority
- mechanism: evidence_audit_file | payer decision: defend_claim_dispute
- price: $189/mo x 1800 buyers x 12 = TAM $4,082,400/yr
- incumbent: AMSA member counsel and one-off transportation attorneys
- free alternative: FMCSA National Consumer Complaint Database printout
- data source: FMCSA SAFER household-goods broker census, public, pullable in days
- aha: The estimate the shipper signed and the van line lost is the only record that answers the complaint.
- kill test: 5 brokers share 90 days of complaint files; 2 of 5 prepay the seat.
- gate score: 10.0/10 | Elo: 1500 | method: vs | session: 0
- notes: VS tail. Buyer count is active HHG brokers who are not van-line captives, not all freight brokers.

## Small passenger vessel deficiency closeout file

- verification: not_run (gate-passing only, not verified)
- payer: owners of USCG-inspected small passenger vessels under 100 gross tons
- decision: close a CG-835 deficiency before the next scheduled inspection date
- mechanism: compliance_filing_seat | payer decision: meet_deadline_mandate
- price: $120/mo x 2500 buyers x 12 = TAM $3,600,000/yr
- incumbent: local marine surveyor hired per deficiency
- free alternative: blank CG-835 and the vessel's last COI PDF
- data source: USCG PSIX inspected-vessel list, public
- aha: The sticker on the wheelhouse is not the deficiency the next inspector still has open.
- kill test: 5 owners share 90 days of CG-835s; 2 prepay closeout tracking.
- gate score: 10.0/10 | Elo: 1500 | method: vs | session: 0
- notes: VS tail. 2,500 is small passenger vessels with a hired master, not every recreational boat.

## AutoTRIZ P19 periodic micro-seal instead of annual packet

- verification: not_run (gate-passing only, not verified)
- payer: commissioned boiler inspection agencies
- decision: replace the annual manufactured report with a periodic seal record each visit
- mechanism: sensor_alert | payer decision: meet_deadline_mandate
- price: $400/mo x 700 buyers x 12 = TAM $3,360,000/yr
- incumbent: annual jurisdiction packet
- free alternative: National Board form
- data source: National Board commissioned-inspector directory and state boiler-office lists
- aha: A visit that is not written down does not extend the certificate, so the period is the product.
- kill test: 5 agencies share a year of visit dates; 2 prepay the periodic record.
- gate score: 10.0/10 | Elo: 1500 | method: autotriz | session: 4
- notes: Same cell 4->31, principles [15, 19, 20]. Applied P19 Periodic action. 700 agencies, not 1,500 inspectors.

## WISP fabric-challenge response file

- verification: not_run (gate-passing only, not verified)
- payer: fixed-wireless ISPs filing in the FCC Broadband Data Collection
- decision: answer a location challenge before BEAD treats the address as already served
- mechanism: registry_attestation | payer decision: win_keep_contract
- price: $250/mo x 1600 buyers x 12 = TAM $4,800,000/yr
- incumbent: CostQuest and carrier consulting shops that price for large telcos
- free alternative: FCC BDC filing portal
- data source: FCC BDC provider list and public challenge download
- aha: The map mark 'served' with no drop at the house is the subsidy, and the portal does not draft the response.
- kill test: 5 WISPs share one challenge cycle; 2 prepay the response file.
- gate score: 10.0/10 | Elo: 1500 | method: vs | session: 0
- notes: VS tail. ~2,000 BDC fixed-wireless filers; 1,600 excludes affiliates of national carriers.

## Independent dealer cash-aggregation filing seat

- verification: not_run (gate-passing only, not verified)
- payer: independent used-auto dealers who take more than $10,000 cash
- decision: file Form 8300 before the 15-day clock on aggregated cash from one buyer
- mechanism: compliance_filing_seat | payer decision: avoid_fine_penalty
- price: $99/mo x 4500 buyers x 12 = TAM $5,346,000/yr
- incumbent: dealer management systems that store the deal and not the cash aggregation
- free alternative: IRS Form 8300 PDF
- data source: state DMV independent-dealer license rosters
- aha: The down payment split across Saturday and Monday is one transaction, and the deal jacket never adds it up.
- kill test: 5 dealers share 90 days of cash receipts; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: vs_cot | session: 1
- notes: Trace: fine is on the dealer, not the salesperson. 4,500 is independents with cash deals, not franchise rooftops.

## Master-meter gas annual report seat

- verification: not_run (gate-passing only, not verified)
- payer: apartment and campus owners who operate master-meter gas distribution
- decision: submit the PHMSA distribution annual report before the operator-ID lapses
- mechanism: compliance_filing_seat | payer decision: avoid_fine_penalty
- price: $80/mo x 4000 buyers x 12 = TAM $3,840,000/yr
- incumbent: utility consultants who ignore master meters
- free alternative: PHMSA portal and operator-ID instructions
- data source: PHMSA operator registry filtered to master-meter gas
- aha: The property manager is a pipeline operator and the lease file is not an annual report.
- kill test: 5 master-meter operators share last year's report; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: vs_cot | session: 1
- notes: Trace: PHMSA master-meter universe is thousands, not all multifamily. 4,000 is the registered subset.

## Part 135 certificate medical-and-program file

- verification: not_run (gate-passing only, not verified)
- payer: on-demand air charter certificate holders with under 10 aircraft
- decision: show a current drug-program registration and pilot medical before a ramp check
- mechanism: record_custody_seat | payer decision: avoid_fine_penalty
- price: $220/mo x 1500 buyers x 12 = TAM $3,960,000/yr
- incumbent: aviation consortiums that already sell the random-test pool
- free alternative: FAA drug-and-alcohol program registration checklist
- data source: FAA Part 135 certificate holder list
- aha: The consortium owns the random draw; the certificate holder still cannot find the registration letter.
- kill test: 5 Part 135 operators share the registration letter; 2 prepay custody of that letter only.
- gate score: 10.0/10 | Elo: 1500 | method: vs_cot | session: 1
- novelty_flag (model caution, not a gate): likely copy of aviation drug-program administrators
- notes: Direct pool products exist. Novelty is only the registration-letter seat, and that may still be a copy. Counted 1,500 small certificates.

## Credit-union small-servicer escrow exception file

- verification: not_run (gate-passing only, not verified)
- payer: credit unions servicing under 5,000 closed-end mortgages
- decision: document the small-servicer escrow analysis exception before the NCUA exam
- mechanism: evidence_audit_file | payer decision: pass_audit
- price: $200/mo x 1500 buyers x 12 = TAM $3,600,000/yr
- incumbent: core processors whose escrow module assumes a large servicer
- free alternative: CFPB small-servicer escrow chart
- data source: NCUA call-report list of credit unions by mortgage count
- aha: The exemption is real only if the exam file shows the loan count the call report already has.
- kill test: 5 credit unions share the last escrow analysis; 2 prepay the exception file.
- gate score: 10.0/10 | Elo: 1500 | method: vs_cot | session: 1
- notes: 1,500 is credit unions under the small-servicer count, from public call reports, not all 4,500 CUs.

## Feed-mill veterinary-feed-directive custody

- verification: not_run (gate-passing only, not verified)
- payer: medicated-feed mills that are not owned by a national nutrition brand
- decision: match each VFD to the batch that used it before an FDA inspection
- mechanism: record_custody_seat | payer decision: avoid_fine_penalty
- price: $400/mo x 700 buyers x 12 = TAM $3,360,000/yr
- incumbent: paper VFD folders in the mill office
- free alternative: FDA VFD guidance and blank form
- data source: FDA medicated feed mill license list
- aha: The directive the veterinarian emailed is not tied to the batch ticket the inspector pulls.
- kill test: 5 mills share 90 days of VFDs and batch tickets; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: vs_cot | session: 1
- notes: Licensed medicated feed mills are a few thousand; 700 is the independent subset that still uses paper.

## RD custody-gap city-license versus sales-tax mismatch

- verification: not_run (gate-passing only, not verified)
- payer: specialty contractors pulling permits in three or more cities
- decision: which city still treats the firm as active after the state sales-tax account moved
- mechanism: registry_attestation | payer decision: reduce_cost
- price: $70/mo x 6000 buyers x 12 = TAM $5,040,000/yr
- incumbent: the permit runner's inbox
- free alternative: each city's business-license lookup page
- data source: city open-data business-license extracts plus state sales-tax permit lists
- aha: The city that still has last year's license will stop the next permit, and no single portal shows all of them.
- kill test: 5 contractors export 90 days of city licenses; 2 prepay the mismatch file.
- gate score: 10.0/10 | Elo: 1500 | method: rd | session: 2
- notes: RD prime=custody gap. 6,000 multi-city contractors is the slice that already pays a permit runner.

## RD record-debt lease-modification memo

- verification: not_run (gate-passing only, not verified)
- payer: controllers at private companies with 15 to 40 real-estate leases
- decision: write the ASC 842 modification memo the auditor asks for when a lease term changes
- mechanism: evidence_audit_file | payer decision: pass_audit
- price: $250/mo x 2000 buyers x 12 = TAM $6,000,000/yr
- incumbent: LeaseQuery, Visual Lease, and CoStar lease-accounting modules
- free alternative: the FASB ASC 842 example and a spreadsheet
- data source: no public lease census; would need auditor-channel introductions
- aha: The modification memo is a sentence in email, and the audit binds on that sentence.
- kill test: 5 controllers share one modification; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: rd | session: 2
- novelty_flag (model caution, not a gate): direct competitor in lease accounting software
- notes: RD prime=record debt. Named incumbents sell this outcome. Gate fields are filled; novelty is not claimed.

## RD regulatory-lag apprentice-ratio log

- verification: not_run (gate-passing only, not verified)
- payer: electrical contractors in states that changed journeyman-to-apprentice ratios since 2024
- decision: prove today's job met today's ratio, not the ratio printed on the 2022 poster
- mechanism: compliance_filing_seat | payer decision: hire_retain
- price: $150/mo x 3000 buyers x 12 = TAM $5,400,000/yr
- incumbent: ABC and IEC poster PDFs
- free alternative: the state statute PDF
- data source: state electrical-board licensee lists and the enrolled bill text
- aha: The ratio changed; the job log still uses the old poster, and the board fines the license.
- kill test: 5 contractors share 90 days of crew logs; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: rd | session: 2
- notes: RD prime=regulatory lag. 3,000 is licensed electrical contractors in the states that actually amended ratios.

## RD silent-penalty pawn daily police upload

- verification: not_run (gate-passing only, not verified)
- payer: independent pawn shops
- decision: upload today's pledges to the police property system before close
- mechanism: compliance_filing_seat | payer decision: avoid_fine_penalty
- price: $90/mo x 4000 buyers x 12 = TAM $4,320,000/yr
- incumbent: LeadsOnline and equivalent police-property networks
- free alternative: the paper police form at the local department
- data source: state pawn license lists
- aha: The ticket the shop writes is already the police record, if someone sends it.
- kill test: 5 shops share 90 days of tickets; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: rd | session: 2
- novelty_flag (model caution, not a gate): direct competitor LeadsOnline
- notes: RD prime=silent penalty. LeadsOnline already sells the upload.

## SIT subtraction seal-number registration

- verification: not_run (gate-passing only, not verified)
- payer: independent grocers and fuel jobbers who own commercial scales or meters
- decision: renew the device registration using the lead-seal number instead of waiting for a sealer visit packet
- mechanism: compliance_filing_seat | payer decision: avoid_fine_penalty
- price: $40/mo x 12000 buyers x 12 = TAM $5,760,000/yr
- incumbent: county weights-and-measures paper renewal
- free alternative: the state device-registration form
- data source: state weights-and-measures device registries where published, plus sealer county lists
- aha: The lead seal number nobody writes down is the renewal.
- kill test: 5 grocers share seal numbers and last renewal; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: sit | session: 3
- notes: SIT subtraction: remove the annual visit packet. 12,000 locations is a multi-state slice, not every US scale.

## SIT multiplication delivery-seal photo

- verification: not_run (gate-passing only, not verified)
- payer: commercial scale dealers
- decision: keep a second seal photo taken at delivery so a later rejection is not the dealer's
- mechanism: evidence_audit_file | payer decision: defend_claim_dispute
- price: $350/mo x 800 buyers x 12 = TAM $3,360,000/yr
- incumbent: the dealer's camera roll
- free alternative: a blank bill of sale
- data source: state scale-dealer and service-agency license lists
- aha: The photo at delivery is a different record from the sealer's photo, and only the first one defends the sale.
- kill test: 5 dealers share 90 days of delivery photos; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: sit | session: 3
- notes: SIT multiplication: a second seal record with a different time. ~800 licensed scale dealers.

## SIT division service-company registration

- verification: not_run (gate-passing only, not verified)
- payer: weights-and-measures service companies that already visit the device
- decision: file the owner's registration as part of the service visit they are already paid for
- mechanism: compliance_filing_seat | payer decision: win_keep_contract
- price: $300/mo x 1500 buyers x 12 = TAM $5,400,000/yr
- incumbent: the device owner, who forgets
- free alternative: county registration counter
- data source: state registered service-agency lists
- aha: The person who already drives to the scale is the only one who can file before the seal expires.
- kill test: 5 service companies file one county renewal in a pilot; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: sit | session: 3
- notes: SIT division: move the filing from the owner to the service company. 1,500 agencies.

## SIT task-unification calibration-is-the-filing

- verification: not_run (gate-passing only, not verified)
- payer: registered scale service agencies
- decision: let the calibration certificate satisfy the county device filing in the same step
- mechanism: registry_attestation | payer decision: pass_audit
- price: $180/mo x 2000 buyers x 12 = TAM $4,320,000/yr
- incumbent: separate calibration PDF and a second county form
- free alternative: NIST Handbook 44 excerpt
- data source: state service-agency registries and county filing instructions
- aha: The certificate the technician already prints is the filing, once the county's fields sit on it.
- kill test: One county accepts the combined certificate in a pilot; 2 agencies prepay to use it.
- gate score: 10.0/10 | Elo: 1500 | method: sit | session: 3
- notes: SIT task unification. 2,000 includes branches; if the true agency count is 1,500 this still clears with price 180.

## SIT attribute-dependency missing-seal price

- verification: not_run (gate-passing only, not verified)
- payer: scale service agencies
- decision: raise the service price when the prior seal photo is missing, and show the owner why
- mechanism: transaction_marketplace | payer decision: capture_revenue
- price: $90/mo x 4000 buyers x 12 = TAM $4,320,000/yr
- incumbent: flat annual service contracts
- free alternative: a paper price sheet
- data source: the agency's own work orders plus state device lists for prospecting
- aha: The missing seal photo is what the contract should have priced, and today it is given away.
- kill test: 5 agencies run the price rule for 90 days; 2 prepay the rule as software.
- gate score: 10.0/10 | Elo: 1500 | method: sit | session: 3
- notes: SIT attribute dependency: price depends on record completeness. 4,000 is technicians' books, may double-count agencies.

## AutoTRIZ P20 continuous open boiler log

- verification: not_run (gate-passing only, not verified)
- payer: small plants that own a jurisdictional boiler and are not utilities
- decision: keep one open log the inspector appends to, instead of manufacturing a new certificate PDF each year
- mechanism: record_custody_seat | payer decision: meet_deadline_mandate
- price: $120/mo x 3000 buyers x 12 = TAM $4,320,000/yr
- incumbent: insurance-carrier inspection bundled with the property policy
- free alternative: jurisdiction boiler certificate application
- data source: state boiler registration extracts where public, plus jurisdiction office lists
- aha: The sticker on the boiler is not the certificate the buyer of the building asks for.
- kill test: 5 plants share the last certificate and the open log; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: autotriz | session: 4
- notes: Same cell, applied P20 Continuity of useful action. 3,000 is small manufacturing plants with a jurisdictional boiler, not every boiler in the US.

## AutoTRIZ P15 second buyer amusement-ride route

- verification: not_run (gate-passing only, not verified)
- payer: family entertainment centers with a state-registered amusement ride
- decision: make the daily inspection area follow which rides actually opened, using principle 15
- mechanism: record_custody_seat | payer decision: avoid_fine_penalty
- price: $100/mo x 3000 buyers x 12 = TAM $3,600,000/yr
- incumbent: paper ASTM F24 daily checklists
- free alternative: a photocopied ASTM checklist
- data source: state amusement-device registration lists
- aha: The ride that did not open is still on yesterday's sheet, and the state fines the sheet.
- kill test: 5 centers share 90 days of daily sheets; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: autotriz | session: 4
- notes: Matrix returned only [15, 19, 20]. This candidate reapplies P15 to a second buyer. It does not add a principle.

## AutoTRIZ P19 second job apiary halt record

- verification: not_run (gate-passing only, not verified)
- payer: migratory beekeepers who cross a state line with a load of colonies
- decision: record a periodic health attestation at each halt, principle 19, before the next state accepts the load
- mechanism: compliance_filing_seat | payer decision: meet_deadline_mandate
- price: $150/mo x 1800 buyers x 12 = TAM $3,240,000/yr
- incumbent: state apiary inspector paper certificates
- free alternative: state apiary certificate form
- data source: state apiary registration lists
- aha: The certificate that expires at the next state line is the load, not the bees.
- kill test: 5 beekeepers share one season of certificates; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: autotriz | session: 4
- notes: Reapplies P19 only. Commercial migratory beekeepers are under 2,000; 1,800 counted.

## Notary-journal analog for remote online notaries

- verification: not_run (gate-passing only, not verified)
- payer: independent remote-online notaries who are not employees of a platform
- decision: keep the journal the state requires when the platform keeps the video
- mechanism: record_custody_seat | payer decision: pass_audit
- price: $30/mo x 10000 buyers x 12 = TAM $3,600,000/yr
- incumbent: Notarize, Proof, and other RON platforms' own archives
- free alternative: state notary journal PDF
- data source: state notary commission lists filtered to RON endorsements where published
- aha: The video the platform stores is not the notary's journal, the way a company server is not a ship's log.
- kill test: 5 notaries export a journal the platform does not give them; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: analogical | session: 5
- novelty_flag (model caution, not a gate): platforms may already export the journal; unverified
- notes: Analogy: ship log vs company server. 10,000 is RON-endorsed independents, an upper bound.

## Brand-inspection analog at sale barns

- verification: not_run (gate-passing only, not verified)
- payer: livestock sale barns
- decision: hold the brand-inspection certificate the buyer needs when the state inspector has left
- mechanism: evidence_audit_file | payer decision: defend_claim_dispute
- price: $250/mo x 1200 buyers x 12 = TAM $3,600,000/yr
- incumbent: state brand-board paper
- free alternative: published brand book PDF
- data source: USDA and state lists of posted livestock markets
- aha: The brand book says who owns the mark; only the inspection slip from that sale says this animal cleared.
- kill test: 5 sale barns share 90 days of inspection slips; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: analogical | session: 5
- notes: Analogy: title insurance. ~1,200 posted auction markets.

## Cemetery perpetual-care trust report

- verification: not_run (gate-passing only, not verified)
- payer: independent cemeteries that must file an annual perpetual-care trust report
- decision: file the trust report the state cemetery board asks for, separate from the lot map
- mechanism: compliance_filing_seat | payer decision: meet_deadline_mandate
- price: $100/mo x 3000 buyers x 12 = TAM $3,600,000/yr
- incumbent: cemetery lot software that maps graves and does not file the trust report
- free alternative: state cemetery-board report form
- data source: state cemetery-board licensee lists
- aha: The map of the graves is not the trust statement the board fines you for skipping.
- kill test: 5 cemeteries share last year's trust report; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: analogical | session: 5
- notes: Analogy: a fund admin statement. 3,000 independent cemeteries that actually have a perpetual-care statute.

## County jail commissary annual report file

- verification: not_run (gate-passing only, not verified)
- payer: county auditors in counties that run their own jail commissary
- decision: show the commissary fund was not commingled before the state jail standard asks
- mechanism: evidence_audit_file | payer decision: pass_audit
- price: $150/mo x 1800 buyers x 12 = TAM $3,240,000/yr
- incumbent: Keefe and Aramark sales reports, which are not the statutory annual report
- free alternative: state jail-standards template
- data source: state jail-standards offices and the Census of Jails county list
- aha: The vendor's sales report is not the commissary fund statement the auditor signs.
- kill test: 5 county auditors share last year's commissary report; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: memo | session: 6
- notes: Memo. 1,800 counties with a sheriff-run commissary, not all 3,000 counties.

## Gas-station underground-tank responsibility calendar

- verification: not_run (gate-passing only, not verified)
- payer: independent gas stations that must show financial responsibility for an underground tank
- decision: renew the state-fund or insurance certificate before the tank's mechanism lapses
- mechanism: record_custody_seat | payer decision: avoid_fine_penalty
- price: $40/mo x 8000 buyers x 12 = TAM $3,840,000/yr
- incumbent: the state UST fund and the station's insurer, who each hold only their own certificate
- free alternative: EPA financial-responsibility options page
- data source: state UST owner registrations, public in many states
- aha: The station is legal on the fund until the certificate in the drawer is the one that expired.
- kill test: 5 stations share the current mechanism certificate; 2 prepay the calendar.
- gate score: 10.0/10 | Elo: 1500 | method: memo | session: 6
- notes: Memo. 8,000 independent stations, not every UST including government and fleet tanks.

## Pupil-transport medical-card expiry chase

- verification: not_run (gate-passing only, not verified)
- payer: private pupil-transportation contractors
- decision: pull a driver before the medical card expires and the state pulls the route
- mechanism: record_custody_seat | payer decision: hire_retain
- price: $200/mo x 2000 buyers x 12 = TAM $4,800,000/yr
- incumbent: the contractor's spreadsheet
- free alternative: FMCSA medical-card form
- data source: state education-department lists of contracted pupil carriers
- aha: The route is awarded to the company and lost on one driver's card.
- kill test: 5 contractors share driver card dates; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: memo | session: 6
- notes: Memo. Not a drug-testing consortium. 2,000 private contractors, not school-district fleets.

## Water-well driller log submission queue

- verification: not_run (gate-passing only, not verified)
- payer: licensed water-well drillers
- decision: submit the well log to the state survey before the next license renewal blocks
- mechanism: compliance_filing_seat | payer decision: avoid_fine_penalty
- price: $80/mo x 3500 buyers x 12 = TAM $3,360,000/yr
- incumbent: mailing a paper log
- free alternative: the state well-log form
- data source: state well-driller license lists
- aha: The hole is done when the crew leaves; the license is blocked when the log never arrives.
- kill test: 5 drillers share 90 days of logs; 2 prepay the queue.
- gate score: 10.0/10 | Elo: 1500 | method: memo | session: 6
- notes: Memo. 3,500 licensed drillers who still file per well, excluding large municipal crews.

## Pre-need funeral trust annual report

- verification: not_run (gate-passing only, not verified)
- payer: independent funeral homes that hold pre-need trust funds
- decision: file the annual pre-need trust report the state board asks for
- mechanism: evidence_audit_file | payer decision: pass_audit
- price: $120/mo x 3000 buyers x 12 = TAM $4,320,000/yr
- incumbent: at-need case software that never opens the trust report
- free alternative: state funeral-board pre-need form
- data source: state funeral-board licensee lists
- aha: The case file for a funeral that happened is not the trust report for funerals that have not.
- kill test: 5 homes share last year's pre-need report; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: memo | session: 6
- notes: Memo. Distinct from first-call transport. 3,000 homes that actually hold pre-need money.

## CoI mobile-home park rent registration

- verification: not_run (gate-passing only, not verified)
- payer: mobile-home park owners in cities with a rent-registration ordinance
- decision: file the annual rent registration before the city presumes a freeze
- mechanism: compliance_filing_seat | payer decision: meet_deadline_mandate
- price: $150/mo x 2000 buyers x 12 = TAM $3,600,000/yr
- incumbent: state manufactured-housing association templates
- free alternative: the city rent-registration form
- data source: state HCD-style mobile-home park registries plus city ordinance lists
- aha: The park is registered with the state and still illegal in the city that never got the rent roll.
- kill test: 5 parks share last year's registration; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: coi | session: 7
- notes: Chain: mandated record without an owner -> the city rent roll. 2,000 parks inside rent-registration cities.

## CoI liquor ownership-change refresh

- verification: not_run (gate-passing only, not verified)
- payer: independent bars and restaurants with a liquor license
- decision: report a 10-percent owner change before the license is the wrong person's
- mechanism: registry_attestation | payer decision: win_keep_contract
- price: $90/mo x 6000 buyers x 12 = TAM $6,480,000/yr
- incumbent: license-filing boutiques
- free alternative: state alcoholic-beverage control owner-change form
- data source: state ABC license rosters
- aha: The license on the wall names a partner who sold last spring.
- kill test: 5 licensees share an owner-change file; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: coi | session: 7
- novelty_flag (model caution, not a gate): license boutiques already file owner changes; may be a copy
- notes: Chain link from registry attestation. 6,000 is on-premise independents, not every license including grocers.

## HOA master-policy wildfire schedule

- verification: not_run (gate-passing only, not verified)
- payer: HOA boards in wildland-urban interface counties whose master policy is up for non-renewal
- decision: deliver the schedule of values and roof inventory the carrier asked for before non-renewal
- mechanism: evidence_audit_file | payer decision: defend_claim_dispute
- price: $250/mo x 4000 buyers x 12 = TAM $12,000,000/yr
- incumbent: the HOA's insurance broker spreadsheet
- free alternative: the carrier's blank schedule-of-values spreadsheet
- data source: state insurance-department non-renewal data calls and county parcel counts of HOAs
- aha: The broker's spreadsheet is not the schedule the carrier will underwrite, and the board finds out at non-renewal.
- kill test: 5 HOA boards share the carrier's request; 2 prepay the schedule file.
- gate score: 10.0/10 | Elo: 1500 | method: multi_persona | session: 8
- notes: Personas: board, broker, carrier. Not defensible-space photos. 4,000 HOAs with a master policy actually in non-renewal, an upper bound.

## Tow-company lien-sale notice packet

- verification: not_run (gate-passing only, not verified)
- payer: independent towing companies that sell vehicles by lien
- decision: send the statutory lien notices before the sale can be unwound
- mechanism: compliance_filing_seat | payer decision: defend_claim_dispute
- price: $75/mo x 5000 buyers x 12 = TAM $4,500,000/yr
- incumbent: Towbook and similar tow-operations software
- free alternative: state DMV lien-sale form
- data source: state towing-company license lists
- aha: The impound photo is not the notice the owner can say they never received.
- kill test: 5 towers share 90 days of lien files; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: multi_persona | session: 8
- novelty_flag (model caution, not a gate): Towbook already sells lien-sale paperwork
- notes: Personas: tower, vehicle owner, DMV. Towbook already has lien modules.

## County recorder pays for rejection rekey

- verification: not_run (gate-passing only, not verified)
- payer: county recorders who re-key rejected e-recordings
- decision: stop re-keying the same bad deed the submitter will send again tomorrow
- mechanism: compliance_filing_seat | payer decision: reduce_cost
- price: $400/mo x 700 buyers x 12 = TAM $3,360,000/yr
- incumbent: Simplifile and CSC, who charge the submitter and do not staff the county desk
- free alternative: the county's rejection stamp
- data source: county recorder fee schedules and published rejection-reason codes
- aha: The county pays the labor for a rejection the submitter experiences as a stamp.
- kill test: 5 recorders share 90 days of rejection reasons; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: provocateur | session: 9
- notes: Inverted payer: the office, not the title company. 700 counties that e-record and will buy. Upper bound.

## Certified-lab well-sample custody for lenders

- verification: not_run (gate-passing only, not verified)
- payer: state-certified labs that run mortgage well-water tests
- decision: produce the chain of custody a VA or FHA loan will accept before the underwriter suspends
- mechanism: record_custody_seat | payer decision: win_keep_contract
- price: $150/mo x 2000 buyers x 12 = TAM $3,600,000/yr
- incumbent: the lab's generic LIMS custody form
- free alternative: EPA method blank and FHA 4000.1 excerpt
- data source: state certified-lab lists plus FHA 4000.1 well-water protocol
- aha: The lender does not reject the water; it rejects a custody form that does not name the protocol.
- kill test: 5 labs share 90 days of suspended-loan feedback; 2 prepay the form.
- gate score: 10.0/10 | Elo: 1500 | method: provocateur | session: 9
- notes: Payer is the lab that loses the lender panel, not the homeowner. 2,000 certified labs that do private-well mortgage work, an upper bound.

## Industrial radiography source-inventory custody

- verification: not_run (gate-passing only, not verified)
- payer: independent industrial radiography firms holding NRC or agreement-state licenses
- decision: reconcile the category source that left the truck before the increased-controls inventory is late
- mechanism: record_custody_seat | payer decision: avoid_fine_penalty
- price: $350/mo x 900 buyers x 12 = TAM $3,780,000/yr
- incumbent: the radiation safety officer's spreadsheet
- free alternative: NRC Form 748 and NSTS guidance PDF
- data source: NRC and agreement-state licensee lists filtered to industrial radiography, public
- aha: The source that left the darkroom is invisible until the inventory itself is the product.
- kill test: 5 RSOs export 90 days of source movements; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: vs | session: 0
- notes: VS tail. ~1,000 US industrial radiography licensees; 900 is the independent subset.

## Outside-CPA MSB exam workpaper seat

- verification: not_run (gate-passing only, not verified)
- payer: CPA firms that examine more than one money-services business a year
- decision: reuse last quarter's exam workpaper when the state asks for the same tie-out again
- mechanism: evidence_audit_file | payer decision: pass_audit
- price: $800/mo x 400 buyers x 12 = TAM $3,840,000/yr
- incumbent: each firm's private workpaper binder
- free alternative: state MSB exam manual PDF
- data source: state MSB licensee rosters plus CPA firm sites that advertise MSB exams
- aha: The examiner already paid for the tie-out; the firm loses it between two clients.
- kill test: 5 CPA firms share one redacted MSB exam file; 2 prepay a seat.
- gate score: 10.0/10 | Elo: 1500 | method: vs | session: 0
- notes: VS tail. Payer is the outside firm, not the MSB. 400 firms is a ceiling, not all CPAs.

## AutoTRIZ P15 dynamic inspector route certificate

- verification: not_run (gate-passing only, not verified)
- payer: independent commissioned boiler inspectors
- decision: issue a certificate whose covered area follows the route walked, not a fixed building list
- mechanism: registry_attestation | payer decision: pass_audit
- price: $220/mo x 1500 buyers x 12 = TAM $3,960,000/yr
- incumbent: jurisdiction certificate forms with a static equipment list
- free alternative: National Board inspection form
- data source: National Board commissioned-inspector directory
- aha: The equipment that was in the room and not on the form is the one the jurisdiction rejects.
- kill test: 5 inspectors share 90 days of route notes; 2 prepay.
- gate score: 10.0/10 | Elo: 1500 | method: autotriz | session: 4
- notes: Contradiction: area of the moving inspection (param 5, index 4) vs ease of manufacture of the certificate (param 32, index 31). Matrix principles [15, 19, 20]. Applied P15 Dynamics.

