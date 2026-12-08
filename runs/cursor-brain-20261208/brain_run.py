"""Cursor-brain 50-idea run. Local model only. No API keys.

Generates 10 sessions x 5 candidates, then scores them with the unchanged
evaluator, dedup memory, and killed list. Does not edit gates.
"""
from __future__ import annotations

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from idea_gen.config import load_config  # noqa: E402
from idea_gen.dedup import DedupMemory, KilledList  # noqa: E402
from idea_gen.evaluator import evaluate  # noqa: E402
from idea_gen.generators import cross_breed  # noqa: E402
from idea_gen.models import Candidate  # noqa: E402
from idea_gen.operators import triz_lookup  # noqa: E402
from idea_gen.portfolio import (  # noqa: E402
    dpp_shortlist,
    embedding_from_text,
    quality_weighted_vendi,
    top_k_by_quality,
)
from idea_gen.tournament import run_paired_tournament  # noqa: E402

# Session 4 matches operators.autotriz_candidates indexing: session % 39, (session*7+3) % 40.
_IMP, _WOR = 4, 31
_TRIZ = triz_lookup(_IMP, _WOR)
assert _TRIZ[:3] == [15, 19, 20], _TRIZ

# Classic principle names for IDs returned by the matrix. Not invented IDs.
_PR = {
    15: "Dynamics",
    19: "Periodic action",
    20: "Continuity of useful action",
}


def idea(**kw) -> dict:
    return kw


# 10 sessions x 5. Tail ideas are specific seats, not the obvious dashboard.
IDEAS: list[dict] = [
    # --- session 0: verbalized sampling, tail p<0.10 ---
    idea(
        name="Household-goods broker complaint evidence seat",
        payer="FMCSA-licensed household-goods brokers under 20 office staff",
        decision="assemble the signed estimate and inventory the carrier lost before FMCSA revokes broker authority",
        price=189, buyers=1800, repeat="monthly",
        mechanism="evidence_audit_file", payer_decision="defend_claim_dispute",
        incumbent="AMSA member counsel and one-off transportation attorneys",
        free_alternative="FMCSA National Consumer Complaint Database printout",
        data_source="FMCSA SAFER household-goods broker census, public, pullable in days",
        aha="The estimate the shipper signed and the van line lost is the only record that answers the complaint.",
        kill_test="5 brokers share 90 days of complaint files; 2 of 5 prepay the seat.",
        method="vs", session=0,
        notes="VS tail. Buyer count is active HHG brokers who are not van-line captives, not all freight brokers.",
    ),
    idea(
        name="Industrial radiography source-inventory custody",
        payer="independent industrial radiography firms holding NRC or agreement-state licenses",
        decision="reconcile the category source that left the truck before the increased-controls inventory is late",
        price=350, buyers=900, repeat="monthly",
        mechanism="record_custody_seat", payer_decision="avoid_fine_penalty",
        incumbent="the radiation safety officer's spreadsheet",
        free_alternative="NRC Form 748 and NSTS guidance PDF",
        data_source="NRC and agreement-state licensee lists filtered to industrial radiography, public",
        aha="The source that left the darkroom is invisible until the inventory itself is the product.",
        kill_test="5 RSOs export 90 days of source movements; 2 prepay.",
        method="vs", session=0,
        notes="VS tail. ~1,000 US industrial radiography licensees; 900 is the independent subset.",
    ),
    idea(
        name="Outside-CPA MSB exam workpaper seat",
        payer="CPA firms that examine more than one money-services business a year",
        decision="reuse last quarter's exam workpaper when the state asks for the same tie-out again",
        price=800, buyers=400, repeat="monthly",
        mechanism="evidence_audit_file", payer_decision="pass_audit",
        incumbent="each firm's private workpaper binder",
        free_alternative="state MSB exam manual PDF",
        data_source="state MSB licensee rosters plus CPA firm sites that advertise MSB exams",
        aha="The examiner already paid for the tie-out; the firm loses it between two clients.",
        kill_test="5 CPA firms share one redacted MSB exam file; 2 prepay a seat.",
        method="vs", session=0,
        notes="VS tail. Payer is the outside firm, not the MSB. 400 firms is a ceiling, not all CPAs.",
    ),
    idea(
        name="Small passenger vessel deficiency closeout file",
        payer="owners of USCG-inspected small passenger vessels under 100 gross tons",
        decision="close a CG-835 deficiency before the next scheduled inspection date",
        price=120, buyers=2500, repeat="monthly",
        mechanism="compliance_filing_seat", payer_decision="meet_deadline_mandate",
        incumbent="local marine surveyor hired per deficiency",
        free_alternative="blank CG-835 and the vessel's last COI PDF",
        data_source="USCG PSIX inspected-vessel list, public",
        aha="The sticker on the wheelhouse is not the deficiency the next inspector still has open.",
        kill_test="5 owners share 90 days of CG-835s; 2 prepay closeout tracking.",
        method="vs", session=0,
        notes="VS tail. 2,500 is small passenger vessels with a hired master, not every recreational boat.",
    ),
    idea(
        name="WISP fabric-challenge response file",
        payer="fixed-wireless ISPs filing in the FCC Broadband Data Collection",
        decision="answer a location challenge before BEAD treats the address as already served",
        price=250, buyers=1600, repeat="monthly",
        mechanism="registry_attestation", payer_decision="win_keep_contract",
        incumbent="CostQuest and carrier consulting shops that price for large telcos",
        free_alternative="FCC BDC filing portal",
        data_source="FCC BDC provider list and public challenge download",
        aha="The map mark 'served' with no drop at the house is the subsidy, and the portal does not draft the response.",
        kill_test="5 WISPs share one challenge cycle; 2 prepay the response file.",
        method="vs", session=0,
        notes="VS tail. ~2,000 BDC fixed-wireless filers; 1,600 excludes affiliates of national carriers.",
    ),
    # --- session 1: VS with an explicit decision trace (vs_cot) ---
    idea(
        name="Independent dealer cash-aggregation filing seat",
        payer="independent used-auto dealers who take more than $10,000 cash",
        decision="file Form 8300 before the 15-day clock on aggregated cash from one buyer",
        price=99, buyers=4500, repeat="monthly",
        mechanism="compliance_filing_seat", payer_decision="avoid_fine_penalty",
        incumbent="dealer management systems that store the deal and not the cash aggregation",
        free_alternative="IRS Form 8300 PDF",
        data_source="state DMV independent-dealer license rosters",
        aha="The down payment split across Saturday and Monday is one transaction, and the deal jacket never adds it up.",
        kill_test="5 dealers share 90 days of cash receipts; 2 prepay.",
        method="vs_cot", session=1,
        notes="Trace: fine is on the dealer, not the salesperson. 4,500 is independents with cash deals, not franchise rooftops.",
    ),
    idea(
        name="Master-meter gas annual report seat",
        payer="apartment and campus owners who operate master-meter gas distribution",
        decision="submit the PHMSA distribution annual report before the operator-ID lapses",
        price=80, buyers=4000, repeat="monthly",
        mechanism="compliance_filing_seat", payer_decision="avoid_fine_penalty",
        incumbent="utility consultants who ignore master meters",
        free_alternative="PHMSA portal and operator-ID instructions",
        data_source="PHMSA operator registry filtered to master-meter gas",
        aha="The property manager is a pipeline operator and the lease file is not an annual report.",
        kill_test="5 master-meter operators share last year's report; 2 prepay.",
        method="vs_cot", session=1,
        notes="Trace: PHMSA master-meter universe is thousands, not all multifamily. 4,000 is the registered subset.",
    ),
    idea(
        name="Part 135 certificate medical-and-program file",
        payer="on-demand air charter certificate holders with under 10 aircraft",
        decision="show a current drug-program registration and pilot medical before a ramp check",
        price=220, buyers=1500, repeat="monthly",
        mechanism="record_custody_seat", payer_decision="avoid_fine_penalty",
        incumbent="aviation consortiums that already sell the random-test pool",
        free_alternative="FAA drug-and-alcohol program registration checklist",
        data_source="FAA Part 135 certificate holder list",
        aha="The consortium owns the random draw; the certificate holder still cannot find the registration letter.",
        kill_test="5 Part 135 operators share the registration letter; 2 prepay custody of that letter only.",
        method="vs_cot", session=1,
        notes="Direct pool products exist. Novelty is only the registration-letter seat, and that may still be a copy. Counted 1,500 small certificates.",
        novelty_flag="likely copy of aviation drug-program administrators",
    ),
    idea(
        name="Credit-union small-servicer escrow exception file",
        payer="credit unions servicing under 5,000 closed-end mortgages",
        decision="document the small-servicer escrow analysis exception before the NCUA exam",
        price=200, buyers=1500, repeat="monthly",
        mechanism="evidence_audit_file", payer_decision="pass_audit",
        incumbent="core processors whose escrow module assumes a large servicer",
        free_alternative="CFPB small-servicer escrow chart",
        data_source="NCUA call-report list of credit unions by mortgage count",
        aha="The exemption is real only if the exam file shows the loan count the call report already has.",
        kill_test="5 credit unions share the last escrow analysis; 2 prepay the exception file.",
        method="vs_cot", session=1,
        notes="1,500 is credit unions under the small-servicer count, from public call reports, not all 4,500 CUs.",
    ),
    idea(
        name="Feed-mill veterinary-feed-directive custody",
        payer="medicated-feed mills that are not owned by a national nutrition brand",
        decision="match each VFD to the batch that used it before an FDA inspection",
        price=400, buyers=700, repeat="monthly",
        mechanism="record_custody_seat", payer_decision="avoid_fine_penalty",
        incumbent="paper VFD folders in the mill office",
        free_alternative="FDA VFD guidance and blank form",
        data_source="FDA medicated feed mill license list",
        aha="The directive the veterinarian emailed is not tied to the batch ticket the inspector pulls.",
        kill_test="5 mills share 90 days of VFDs and batch tickets; 2 prepay.",
        method="vs_cot", session=1,
        notes="Licensed medicated feed mills are a few thousand; 700 is the independent subset that still uses paper.",
    ),
    # --- session 2: recoding-decoding (prime + diverted boundary) ---
    idea(
        name="RD custody-gap city-license versus sales-tax mismatch",
        payer="specialty contractors pulling permits in three or more cities",
        decision="which city still treats the firm as active after the state sales-tax account moved",
        price=70, buyers=6000, repeat="monthly",
        mechanism="registry_attestation", payer_decision="reduce_cost",
        incumbent="the permit runner's inbox",
        free_alternative="each city's business-license lookup page",
        data_source="city open-data business-license extracts plus state sales-tax permit lists",
        aha="The city that still has last year's license will stop the next permit, and no single portal shows all of them.",
        kill_test="5 contractors export 90 days of city licenses; 2 prepay the mismatch file.",
        method="rd", session=2,
        notes="RD prime=custody gap. 6,000 multi-city contractors is the slice that already pays a permit runner.",
    ),
    idea(
        name="RD record-debt lease-modification memo",
        payer="controllers at private companies with 15 to 40 real-estate leases",
        decision="write the ASC 842 modification memo the auditor asks for when a lease term changes",
        price=250, buyers=2000, repeat="monthly",
        mechanism="evidence_audit_file", payer_decision="pass_audit",
        incumbent="LeaseQuery, Visual Lease, and CoStar lease-accounting modules",
        free_alternative="the FASB ASC 842 example and a spreadsheet",
        data_source="no public lease census; would need auditor-channel introductions",
        aha="The modification memo is a sentence in email, and the audit binds on that sentence.",
        kill_test="5 controllers share one modification; 2 prepay.",
        method="rd", session=2,
        notes="RD prime=record debt. Named incumbents sell this outcome. Gate fields are filled; novelty is not claimed.",
        novelty_flag="direct competitor in lease accounting software",
    ),
    idea(
        name="RD regulatory-lag apprentice-ratio log",
        payer="electrical contractors in states that changed journeyman-to-apprentice ratios since 2024",
        decision="prove today's job met today's ratio, not the ratio printed on the 2022 poster",
        price=150, buyers=3000, repeat="monthly",
        mechanism="compliance_filing_seat", payer_decision="hire_retain",
        incumbent="ABC and IEC poster PDFs",
        free_alternative="the state statute PDF",
        data_source="state electrical-board licensee lists and the enrolled bill text",
        aha="The ratio changed; the job log still uses the old poster, and the board fines the license.",
        kill_test="5 contractors share 90 days of crew logs; 2 prepay.",
        method="rd", session=2,
        notes="RD prime=regulatory lag. 3,000 is licensed electrical contractors in the states that actually amended ratios.",
    ),
    idea(
        name="RD silent-penalty pawn daily police upload",
        payer="independent pawn shops",
        decision="upload today's pledges to the police property system before close",
        price=90, buyers=4000, repeat="monthly",
        mechanism="compliance_filing_seat", payer_decision="avoid_fine_penalty",
        incumbent="LeadsOnline and equivalent police-property networks",
        free_alternative="the paper police form at the local department",
        data_source="state pawn license lists",
        aha="The ticket the shop writes is already the police record, if someone sends it.",
        kill_test="5 shops share 90 days of tickets; 2 prepay.",
        method="rd", session=2,
        notes="RD prime=silent penalty. LeadsOnline already sells the upload.",
        novelty_flag="direct competitor LeadsOnline",
    ),
    idea(
        name="RD dashboard of city license status",
        payer="specialty contractors",
        decision="see license status",
        price=40, buyers=8000, repeat="monthly",
        mechanism="forecast_prediction", payer_decision="reduce_cost",
        incumbent="",
        free_alternative="",
        data_source="",
        aha="",
        kill_test="",
        method="rd", session=2,
        notes="RD boundary that collapsed into a dashboard. Fields left blank on purpose so gates kill it.",
    ),
    # --- session 3: SIT five closed-world templates. Job: weights-and-measures device registration. ---
    idea(
        name="SIT subtraction seal-number registration",
        payer="independent grocers and fuel jobbers who own commercial scales or meters",
        decision="renew the device registration using the lead-seal number instead of waiting for a sealer visit packet",
        price=40, buyers=12000, repeat="monthly",
        mechanism="compliance_filing_seat", payer_decision="avoid_fine_penalty",
        incumbent="county weights-and-measures paper renewal",
        free_alternative="the state device-registration form",
        data_source="state weights-and-measures device registries where published, plus sealer county lists",
        aha="The lead seal number nobody writes down is the renewal.",
        kill_test="5 grocers share seal numbers and last renewal; 2 prepay.",
        method="sit", session=3,
        notes="SIT subtraction: remove the annual visit packet. 12,000 locations is a multi-state slice, not every US scale.",
        sit="subtraction",
    ),
    idea(
        name="SIT multiplication delivery-seal photo",
        payer="commercial scale dealers",
        decision="keep a second seal photo taken at delivery so a later rejection is not the dealer's",
        price=350, buyers=800, repeat="monthly",
        mechanism="evidence_audit_file", payer_decision="defend_claim_dispute",
        incumbent="the dealer's camera roll",
        free_alternative="a blank bill of sale",
        data_source="state scale-dealer and service-agency license lists",
        aha="The photo at delivery is a different record from the sealer's photo, and only the first one defends the sale.",
        kill_test="5 dealers share 90 days of delivery photos; 2 prepay.",
        method="sit", session=3,
        notes="SIT multiplication: a second seal record with a different time. ~800 licensed scale dealers.",
        sit="multiplication",
    ),
    idea(
        name="SIT division service-company registration",
        payer="weights-and-measures service companies that already visit the device",
        decision="file the owner's registration as part of the service visit they are already paid for",
        price=300, buyers=1500, repeat="monthly",
        mechanism="compliance_filing_seat", payer_decision="win_keep_contract",
        incumbent="the device owner, who forgets",
        free_alternative="county registration counter",
        data_source="state registered service-agency lists",
        aha="The person who already drives to the scale is the only one who can file before the seal expires.",
        kill_test="5 service companies file one county renewal in a pilot; 2 prepay.",
        method="sit", session=3,
        notes="SIT division: move the filing from the owner to the service company. 1,500 agencies.",
        sit="division",
    ),
    idea(
        name="SIT task-unification calibration-is-the-filing",
        payer="registered scale service agencies",
        decision="let the calibration certificate satisfy the county device filing in the same step",
        price=180, buyers=2000, repeat="monthly",
        mechanism="registry_attestation", payer_decision="pass_audit",
        incumbent="separate calibration PDF and a second county form",
        free_alternative="NIST Handbook 44 excerpt",
        data_source="state service-agency registries and county filing instructions",
        aha="The certificate the technician already prints is the filing, once the county's fields sit on it.",
        kill_test="One county accepts the combined certificate in a pilot; 2 agencies prepay to use it.",
        method="sit", session=3,
        notes="SIT task unification. 2,000 includes branches; if the true agency count is 1,500 this still clears with price 180.",
        sit="task_unification",
    ),
    idea(
        name="SIT attribute-dependency missing-seal price",
        payer="scale service agencies",
        decision="raise the service price when the prior seal photo is missing, and show the owner why",
        price=90, buyers=4000, repeat="monthly",
        mechanism="transaction_marketplace", payer_decision="capture_revenue",
        incumbent="flat annual service contracts",
        free_alternative="a paper price sheet",
        data_source="the agency's own work orders plus state device lists for prospecting",
        aha="The missing seal photo is what the contract should have priced, and today it is given away.",
        kill_test="5 agencies run the price rule for 90 days; 2 prepay the rule as software.",
        method="sit", session=3,
        notes="SIT attribute dependency: price depends on record completeness. 4,000 is technicians' books, may double-count agencies.",
        sit="attribute_dependency",
    ),
    # --- session 4: AutoTRIZ, matrix[4][31] = 15, 19, 20 only ---
    idea(
        name="AutoTRIZ P15 dynamic inspector route certificate",
        payer="independent commissioned boiler inspectors",
        decision="issue a certificate whose covered area follows the route walked, not a fixed building list",
        price=220, buyers=1500, repeat="monthly",
        mechanism="registry_attestation", payer_decision="pass_audit",
        incumbent="jurisdiction certificate forms with a static equipment list",
        free_alternative="National Board inspection form",
        data_source="National Board commissioned-inspector directory",
        aha="The equipment that was in the room and not on the form is the one the jurisdiction rejects.",
        kill_test="5 inspectors share 90 days of route notes; 2 prepay.",
        method="autotriz", session=4,
        notes=f"Contradiction: area of the moving inspection (param 5, index {_IMP}) vs ease of manufacture of the certificate (param 32, index {_WOR}). Matrix principles {_TRIZ}. Applied P15 {_PR[15]}.",
        triz_principle=15,
    ),
    idea(
        name="AutoTRIZ P19 periodic micro-seal instead of annual packet",
        payer="commissioned boiler inspection agencies",
        decision="replace the annual manufactured report with a periodic seal record each visit",
        price=400, buyers=700, repeat="monthly",
        mechanism="sensor_alert", payer_decision="meet_deadline_mandate",
        incumbent="annual jurisdiction packet",
        free_alternative="National Board form",
        data_source="National Board commissioned-inspector directory and state boiler-office lists",
        aha="A visit that is not written down does not extend the certificate, so the period is the product.",
        kill_test="5 agencies share a year of visit dates; 2 prepay the periodic record.",
        method="autotriz", session=4,
        notes=f"Same cell {_IMP}->{_WOR}, principles {_TRIZ}. Applied P19 {_PR[19]}. 700 agencies, not 1,500 inspectors.",
        triz_principle=19,
    ),
    idea(
        name="AutoTRIZ P20 continuous open boiler log",
        payer="small plants that own a jurisdictional boiler and are not utilities",
        decision="keep one open log the inspector appends to, instead of manufacturing a new certificate PDF each year",
        price=120, buyers=3000, repeat="monthly",
        mechanism="record_custody_seat", payer_decision="meet_deadline_mandate",
        incumbent="insurance-carrier inspection bundled with the property policy",
        free_alternative="jurisdiction boiler certificate application",
        data_source="state boiler registration extracts where public, plus jurisdiction office lists",
        aha="The sticker on the boiler is not the certificate the buyer of the building asks for.",
        kill_test="5 plants share the last certificate and the open log; 2 prepay.",
        method="autotriz", session=4,
        notes=f"Same cell, applied P20 {_PR[20]}. 3,000 is small manufacturing plants with a jurisdictional boiler, not every boiler in the US.",
        triz_principle=20,
    ),
    idea(
        name="AutoTRIZ P15 second buyer amusement-ride route",
        payer="family entertainment centers with a state-registered amusement ride",
        decision="make the daily inspection area follow which rides actually opened, using principle 15",
        price=100, buyers=3000, repeat="monthly",
        mechanism="record_custody_seat", payer_decision="avoid_fine_penalty",
        incumbent="paper ASTM F24 daily checklists",
        free_alternative="a photocopied ASTM checklist",
        data_source="state amusement-device registration lists",
        aha="The ride that did not open is still on yesterday's sheet, and the state fines the sheet.",
        kill_test="5 centers share 90 days of daily sheets; 2 prepay.",
        method="autotriz", session=4,
        notes=f"Matrix returned only {_TRIZ}. This candidate reapplies P15 to a second buyer. It does not add a principle.",
        triz_principle=15,
    ),
    idea(
        name="AutoTRIZ P19 second job apiary halt record",
        payer="migratory beekeepers who cross a state line with a load of colonies",
        decision="record a periodic health attestation at each halt, principle 19, before the next state accepts the load",
        price=150, buyers=1800, repeat="monthly",
        mechanism="compliance_filing_seat", payer_decision="meet_deadline_mandate",
        incumbent="state apiary inspector paper certificates",
        free_alternative="state apiary certificate form",
        data_source="state apiary registration lists",
        aha="The certificate that expires at the next state line is the load, not the bees.",
        kill_test="5 beekeepers share one season of certificates; 2 prepay.",
        method="autotriz", session=4,
        notes=f"Reapplies P19 only. Commercial migratory beekeepers are under 2,000; 1,800 counted.",
        triz_principle=19,
    ),
    # --- session 5: analogical prompting ---
    idea(
        name="Notary-journal analog for remote online notaries",
        payer="independent remote-online notaries who are not employees of a platform",
        decision="keep the journal the state requires when the platform keeps the video",
        price=30, buyers=10000, repeat="monthly",
        mechanism="record_custody_seat", payer_decision="pass_audit",
        incumbent="Notarize, Proof, and other RON platforms' own archives",
        free_alternative="state notary journal PDF",
        data_source="state notary commission lists filtered to RON endorsements where published",
        aha="The video the platform stores is not the notary's journal, the way a company server is not a ship's log.",
        kill_test="5 notaries export a journal the platform does not give them; 2 prepay.",
        method="analogical", session=5,
        notes="Analogy: ship log vs company server. 10,000 is RON-endorsed independents, an upper bound.",
        novelty_flag="platforms may already export the journal; unverified",
    ),
    idea(
        name="Brand-inspection analog at sale barns",
        payer="livestock sale barns",
        decision="hold the brand-inspection certificate the buyer needs when the state inspector has left",
        price=250, buyers=1200, repeat="monthly",
        mechanism="evidence_audit_file", payer_decision="defend_claim_dispute",
        incumbent="state brand-board paper",
        free_alternative="published brand book PDF",
        data_source="USDA and state lists of posted livestock markets",
        aha="The brand book says who owns the mark; only the inspection slip from that sale says this animal cleared.",
        kill_test="5 sale barns share 90 days of inspection slips; 2 prepay.",
        method="analogical", session=5,
        notes="Analogy: title insurance. ~1,200 posted auction markets.",
    ),
    idea(
        name="Customs-broker analog for grocery prior notice",
        payer="independent ethnic grocers who import food and do not retain a customs broker",
        decision="file FDA prior notice before the shipment arrives",
        price=60, buyers=2000, repeat="monthly",
        mechanism="compliance_filing_seat", payer_decision="avoid_fine_penalty",
        incumbent="customs brokers who bundle prior notice into a freight invoice",
        free_alternative="FDA Prior Notice System Interface, which is free",
        data_source="FDA food-facility registration is not a grocer list; state retail food licenses are a proxy only",
        aha="Prior notice is free and still late, because the grocer hears about the container from the trucker.",
        kill_test="5 grocers share 90 days of arrivals; 2 prepay despite PNSI being free.",
        method="analogical", session=5,
        notes="Analogy: customs broker. Honest TAM uses 2,000 unbrokered grocers. price*12*buyers = 1.44e6, under the floor.",
    ),
    idea(
        name="Charter-surety analog for public charter operators",
        payer="DOT Part 380 public charter operators",
        decision="keep the surety and the participant contract the depository bank asks for",
        price=500, buyers=200, repeat="monthly",
        mechanism="evidence_audit_file", payer_decision="win_keep_contract",
        incumbent="the operator's lawyer",
        free_alternative="DOT public-charter prospectus instructions",
        data_source="DOT public-charter prospectus filings",
        aha="The surety is not the participant contract, and the bank holds one of them.",
        kill_test="5 operators share a prospectus; 2 prepay.",
        method="analogical", session=5,
        notes="Analogy: claims administrator. Honest count of active Part 380 operators is about 200. TAM under the floor.",
    ),
    idea(
        name="Cemetery perpetual-care trust report",
        payer="independent cemeteries that must file an annual perpetual-care trust report",
        decision="file the trust report the state cemetery board asks for, separate from the lot map",
        price=100, buyers=3000, repeat="monthly",
        mechanism="compliance_filing_seat", payer_decision="meet_deadline_mandate",
        incumbent="cemetery lot software that maps graves and does not file the trust report",
        free_alternative="state cemetery-board report form",
        data_source="state cemetery-board licensee lists",
        aha="The map of the graves is not the trust statement the board fines you for skipping.",
        kill_test="5 cemeteries share last year's trust report; 2 prepay.",
        method="analogical", session=5,
        notes="Analogy: a fund admin statement. 3,000 independent cemeteries that actually have a perpetual-care statute.",
    ),
    # --- session 6: memo (one seat, one payer, one number) ---
    idea(
        name="County jail commissary annual report file",
        payer="county auditors in counties that run their own jail commissary",
        decision="show the commissary fund was not commingled before the state jail standard asks",
        price=150, buyers=1800, repeat="monthly",
        mechanism="evidence_audit_file", payer_decision="pass_audit",
        incumbent="Keefe and Aramark sales reports, which are not the statutory annual report",
        free_alternative="state jail-standards template",
        data_source="state jail-standards offices and the Census of Jails county list",
        aha="The vendor's sales report is not the commissary fund statement the auditor signs.",
        kill_test="5 county auditors share last year's commissary report; 2 prepay.",
        method="memo", session=6,
        notes="Memo. 1,800 counties with a sheriff-run commissary, not all 3,000 counties.",
    ),
    idea(
        name="Gas-station underground-tank responsibility calendar",
        payer="independent gas stations that must show financial responsibility for an underground tank",
        decision="renew the state-fund or insurance certificate before the tank's mechanism lapses",
        price=40, buyers=8000, repeat="monthly",
        mechanism="record_custody_seat", payer_decision="avoid_fine_penalty",
        incumbent="the state UST fund and the station's insurer, who each hold only their own certificate",
        free_alternative="EPA financial-responsibility options page",
        data_source="state UST owner registrations, public in many states",
        aha="The station is legal on the fund until the certificate in the drawer is the one that expired.",
        kill_test="5 stations share the current mechanism certificate; 2 prepay the calendar.",
        method="memo", session=6,
        notes="Memo. 8,000 independent stations, not every UST including government and fleet tanks.",
    ),
    idea(
        name="Pupil-transport medical-card expiry chase",
        payer="private pupil-transportation contractors",
        decision="pull a driver before the medical card expires and the state pulls the route",
        price=200, buyers=2000, repeat="monthly",
        mechanism="record_custody_seat", payer_decision="hire_retain",
        incumbent="the contractor's spreadsheet",
        free_alternative="FMCSA medical-card form",
        data_source="state education-department lists of contracted pupil carriers",
        aha="The route is awarded to the company and lost on one driver's card.",
        kill_test="5 contractors share driver card dates; 2 prepay.",
        method="memo", session=6,
        notes="Memo. Not a drug-testing consortium. 2,000 private contractors, not school-district fleets.",
    ),
    idea(
        name="Water-well driller log submission queue",
        payer="licensed water-well drillers",
        decision="submit the well log to the state survey before the next license renewal blocks",
        price=80, buyers=3500, repeat="monthly",
        mechanism="compliance_filing_seat", payer_decision="avoid_fine_penalty",
        incumbent="mailing a paper log",
        free_alternative="the state well-log form",
        data_source="state well-driller license lists",
        aha="The hole is done when the crew leaves; the license is blocked when the log never arrives.",
        kill_test="5 drillers share 90 days of logs; 2 prepay the queue.",
        method="memo", session=6,
        notes="Memo. 3,500 licensed drillers who still file per well, excluding large municipal crews.",
    ),
    idea(
        name="Pre-need funeral trust annual report",
        payer="independent funeral homes that hold pre-need trust funds",
        decision="file the annual pre-need trust report the state board asks for",
        price=120, buyers=3000, repeat="monthly",
        mechanism="evidence_audit_file", payer_decision="pass_audit",
        incumbent="at-need case software that never opens the trust report",
        free_alternative="state funeral-board pre-need form",
        data_source="state funeral-board licensee lists",
        aha="The case file for a funeral that happened is not the trust report for funerals that have not.",
        kill_test="5 homes share last year's pre-need report; 2 prepay.",
        method="memo", session=6,
        notes="Memo. Distinct from first-call transport. 3,000 homes that actually hold pre-need money.",
    ),
    # --- session 7: chain of ideas ---
    idea(
        name="CoI mobile-home park rent registration",
        payer="mobile-home park owners in cities with a rent-registration ordinance",
        decision="file the annual rent registration before the city presumes a freeze",
        price=150, buyers=2000, repeat="monthly",
        mechanism="compliance_filing_seat", payer_decision="meet_deadline_mandate",
        incumbent="state manufactured-housing association templates",
        free_alternative="the city rent-registration form",
        data_source="state HCD-style mobile-home park registries plus city ordinance lists",
        aha="The park is registered with the state and still illegal in the city that never got the rent roll.",
        kill_test="5 parks share last year's registration; 2 prepay.",
        method="coi", session=7,
        notes="Chain: mandated record without an owner -> the city rent roll. 2,000 parks inside rent-registration cities.",
    ),
    idea(
        name="CoI liquor ownership-change refresh",
        payer="independent bars and restaurants with a liquor license",
        decision="report a 10-percent owner change before the license is the wrong person's",
        price=90, buyers=6000, repeat="monthly",
        mechanism="registry_attestation", payer_decision="win_keep_contract",
        incumbent="license-filing boutiques",
        free_alternative="state alcoholic-beverage control owner-change form",
        data_source="state ABC license rosters",
        aha="The license on the wall names a partner who sold last spring.",
        kill_test="5 licensees share an owner-change file; 2 prepay.",
        method="coi", session=7,
        notes="Chain link from registry attestation. 6,000 is on-premise independents, not every license including grocers.",
        novelty_flag="license boutiques already file owner changes; may be a copy",
    ),
    idea(
        name="CoI pesticide-hour ledger for counties",
        payer="county agriculture offices that audit applicator continuing education",
        decision="sample applicator hour ledgers without visiting each applicator",
        price=500, buyers=400, repeat="monthly",
        mechanism="evidence_audit_file", payer_decision="pass_audit",
        incumbent="paper hour certificates in a drawer",
        free_alternative="state applicator CE rules PDF",
        data_source="state applicator license counts by county",
        aha="The county is audited on hours it does not hold.",
        kill_test="5 counties share a sample; 2 prepay.",
        method="coi", session=7,
        notes="Honest buyer count is county offices, about 400 that run this program. TAM under the floor.",
    ),
    idea(
        name="CoI pyrotechnic show-permit file",
        payer="small fireworks display companies",
        decision="assemble the local fire permit and the operator license for one show",
        price=400, buyers=400, repeat="monthly",
        mechanism="compliance_filing_seat", payer_decision="meet_deadline_mandate",
        incumbent="the display company's binder",
        free_alternative="ATF and local fire permit forms",
        data_source="ATF explosives-licensee list filtered to display fireworks",
        aha="The federal license does not open the city show.",
        kill_test="5 companies share a season of permits; 2 prepay.",
        method="coi", session=7,
        notes="About 400 display companies. TAM under the floor on purpose.",
    ),
    idea(
        name="CoI dental-lab exposure plan with no kill test",
        payer="independent dental labs",
        decision="sign the annual bloodborne-pathogen exposure-control review",
        price=60, buyers=4000, repeat="monthly",
        mechanism="compliance_filing_seat", payer_decision="avoid_fine_penalty",
        incumbent="OSHA consultants",
        free_alternative="OSHA exposure-control sample plan",
        data_source="state dental-lab registrations where they exist",
        aha="The plan unsigned this year is the citation.",
        kill_test="",
        method="coi", session=7,
        notes="Kill test omitted so gate 7 fails. TAM would be 2.88e6 even if the test existed, also under the floor.",
    ),
    # --- session 8: multi-persona (operator, insurer, auditor) ---
    idea(
        name="HOA master-policy wildfire schedule",
        payer="HOA boards in wildland-urban interface counties whose master policy is up for non-renewal",
        decision="deliver the schedule of values and roof inventory the carrier asked for before non-renewal",
        price=250, buyers=4000, repeat="monthly",
        mechanism="evidence_audit_file", payer_decision="defend_claim_dispute",
        incumbent="the HOA's insurance broker spreadsheet",
        free_alternative="the carrier's blank schedule-of-values spreadsheet",
        data_source="state insurance-department non-renewal data calls and county parcel counts of HOAs",
        aha="The broker's spreadsheet is not the schedule the carrier will underwrite, and the board finds out at non-renewal.",
        kill_test="5 HOA boards share the carrier's request; 2 prepay the schedule file.",
        method="multi_persona", session=8,
        notes="Personas: board, broker, carrier. Not defensible-space photos. 4,000 HOAs with a master policy actually in non-renewal, an upper bound.",
    ),
    idea(
        name="Tow-company lien-sale notice packet",
        payer="independent towing companies that sell vehicles by lien",
        decision="send the statutory lien notices before the sale can be unwound",
        price=75, buyers=5000, repeat="monthly",
        mechanism="compliance_filing_seat", payer_decision="defend_claim_dispute",
        incumbent="Towbook and similar tow-operations software",
        free_alternative="state DMV lien-sale form",
        data_source="state towing-company license lists",
        aha="The impound photo is not the notice the owner can say they never received.",
        kill_test="5 towers share 90 days of lien files; 2 prepay.",
        method="multi_persona", session=8,
        notes="Personas: tower, vehicle owner, DMV. Towbook already has lien modules.",
        novelty_flag="Towbook already sells lien-sale paperwork",
    ),
    idea(
        name="Cottage-food cap attestation for operators",
        payer="cottage-food operators",
        decision="stay under the statutory gross-sales cap or lose the exemption",
        price=15, buyers=8000, repeat="monthly",
        mechanism="registry_attestation", payer_decision="avoid_fine_penalty",
        incumbent="a notebook of sales",
        free_alternative="state cottage-food law PDF",
        data_source="county environmental-health cottage-food registrant lists where published",
        aha="The cap is annual and the sales are weekly, so the exemption dies in November.",
        kill_test="5 operators share a year of sales; 2 prepay.",
        method="multi_persona", session=8,
        notes="Honest price is what a home operator will pay. 15*12*8000 = 1.44e6, under the floor.",
    ),
    idea(
        name="School radon testing program Iowa-first",
        payer="Iowa school districts",
        decision="schedule radon tests",
        price=200, buyers=300, repeat="monthly",
        mechanism="sensor_alert", payer_decision="avoid_fine_penalty",
        incumbent="county health departments",
        free_alternative="state radon pamphlet",
        data_source="state school directory",
        aha="A test nobody schedules is still a mandate.",
        kill_test="5 districts share results; 2 prepay.",
        method="multi_persona", session=8,
        notes="Intentional near-duplicate of the killed-list entry of the same name, to confirm the block.",
    ),
    idea(
        name="Self-storage lien notice without an incumbent",
        payer="self-storage facilities",
        decision="send the state lien notice before an auction",
        price=50, buyers=8000, repeat="monthly",
        mechanism="compliance_filing_seat", payer_decision="avoid_fine_penalty",
        incumbent="",
        free_alternative="state self-storage statute",
        data_source="state facility lists are incomplete",
        aha="The auction is void if the notice date is wrong.",
        kill_test="5 facilities share notices; 2 prepay.",
        method="multi_persona", session=8,
        notes="Incumbent left blank so gate 2 fails. SiteLink is the real incumbent and was omitted on purpose.",
    ),
    # --- session 9: provocateur, invert who pays ---
    idea(
        name="State survey pays for well-log completeness",
        payer="state geological surveys",
        decision="buy a completeness score on well logs drillers already owe",
        price=2000, buyers=40, repeat="monthly",
        mechanism="forecast_prediction", payer_decision="reduce_cost",
        incumbent="the survey's own clerks",
        free_alternative="the statute that already requires the log",
        data_source="state survey contact pages",
        aha="The survey is the one harmed by the missing log, so it should pay.",
        kill_test="5 surveys share a backlog; 2 prepay.",
        method="provocateur", session=9,
        notes="Inverted payer from the driller. 40 surveys. TAM 0.96e6, under the floor. The inversion fails the size test.",
    ),
    idea(
        name="County recorder pays for rejection rekey",
        payer="county recorders who re-key rejected e-recordings",
        decision="stop re-keying the same bad deed the submitter will send again tomorrow",
        price=400, buyers=700, repeat="monthly",
        mechanism="compliance_filing_seat", payer_decision="reduce_cost",
        incumbent="Simplifile and CSC, who charge the submitter and do not staff the county desk",
        free_alternative="the county's rejection stamp",
        data_source="county recorder fee schedules and published rejection-reason codes",
        aha="The county pays the labor for a rejection the submitter experiences as a stamp.",
        kill_test="5 recorders share 90 days of rejection reasons; 2 prepay.",
        method="provocateur", session=9,
        notes="Inverted payer: the office, not the title company. 700 counties that e-record and will buy. Upper bound.",
    ),
    idea(
        name="Certified-lab well-sample custody for lenders",
        payer="state-certified labs that run mortgage well-water tests",
        decision="produce the chain of custody a VA or FHA loan will accept before the underwriter suspends",
        price=150, buyers=2000, repeat="monthly",
        mechanism="record_custody_seat", payer_decision="win_keep_contract",
        incumbent="the lab's generic LIMS custody form",
        free_alternative="EPA method blank and FHA 4000.1 excerpt",
        data_source="state certified-lab lists plus FHA 4000.1 well-water protocol",
        aha="The lender does not reject the water; it rejects a custody form that does not name the protocol.",
        kill_test="5 labs share 90 days of suspended-loan feedback; 2 prepay the form.",
        method="provocateur", session=9,
        notes="Payer is the lab that loses the lender panel, not the homeowner. 2,000 certified labs that do private-well mortgage work, an upper bound.",
    ),
    idea(
        name="Sale-barn brand slip restated as the same seat",
        payer="livestock sale barns",
        decision="hold the brand-inspection certificate the buyer needs when the state inspector has left",
        price=250, buyers=1200, repeat="monthly",
        mechanism="evidence_audit_file", payer_decision="defend_claim_dispute",
        incumbent="state brand-board paper",
        free_alternative="published brand book PDF",
        data_source="USDA and state lists of posted livestock markets",
        aha="The brand book says who owns the mark; only the inspection slip from that sale says this animal cleared.",
        kill_test="5 sale barns share 90 days of inspection slips; 2 prepay.",
        method="provocateur", session=9,
        notes="Deliberate near-copy of the sale-barn idea so in-run dedup fires.",
    ),
    idea(
        name="Concierge commissary report with no repeat",
        payer="county auditors",
        decision="type one commissary report",
        price=500, buyers=1800, repeat="",
        mechanism="concierge_service", payer_decision="pass_audit",
        incumbent="Keefe sales report",
        free_alternative="state jail-standards template",
        data_source="Census of Jails",
        aha="A typed report is the filing.",
        kill_test="5 auditors ask for one report.",
        method="provocateur", session=9,
        notes="Concierge with an empty repeat string, so the consulting gate fails.",
    ),
]


def main() -> int:
    assert len(IDEAS) == 50, len(IDEAS)
    by_s: dict[int, int] = {}
    for row in IDEAS:
        by_s[row["session"]] = by_s.get(row["session"], 0) + 1
    assert by_s == {i: 5 for i in range(10)}, by_s

    cfg = load_config(os.path.join(ROOT, "config.yaml"))
    killed = KilledList(os.path.join(ROOT, cfg["killed_list_path"]))
    dedup = DedupMemory(
        cfg["dedup"]["embedding_cosine_threshold"],
        cfg["dedup"]["near_duplicate_jaccard"],
    )
    out_dir = os.path.dirname(os.path.abspath(__file__))
    survivors = []
    killed_log = []
    stats = {"generated": 0, "deduped": 0, "killed_list_blocked": 0, "gate_killed": 0}
    gate_counts: dict[str, int] = {}

    for row in IDEAS:
        stats["generated"] += 1
        cand = Candidate(
            name=row["name"],
            payer=row.get("payer", ""),
            decision=row.get("decision", ""),
            price_per_month=row.get("price"),
            buyers=row.get("buyers"),
            repeat=row.get("repeat", ""),
            incumbent=row.get("incumbent", ""),
            free_alternative=row.get("free_alternative", ""),
            data_source=row.get("data_source", ""),
            aha=row.get("aha", ""),
            mechanism=row["mechanism"],
            payer_decision=row["payer_decision"],
            method=row["method"],
            session=row["session"],
            kill_test=row.get("kill_test", ""),
            notes=row.get("notes", ""),
            contradiction_or_inversion=(
                f"TRIZ P{row['triz_principle']} from cell ({_IMP},{_WOR})={_TRIZ}"
                if "triz_principle" in row else ""
            ),
        )
        dup, reason, _ = dedup.check(cand.text())
        if dup:
            stats["deduped"] += 1
            killed_log.append({
                "name": cand.name, "verdict": "DEDUP",
                "kill_reason": reason,
                "improved_version": (
                    "[fix: dedup] Change the payer or the record so this is a new seat, "
                    "not a restatement of an idea already in this run."
                ),
                "method": cand.method, "session": cand.session,
                "tam": cand.tam(), "notes": cand.notes,
            })
            continue
        dedup.add(cand.text())
        km, kscore = killed.match(cand.text(), cfg["dedup"]["killed_jaccard"])
        if km:
            stats["killed_list_blocked"] += 1
            killed_log.append({
                "name": cand.name, "verdict": "KILLED-LIST",
                "kill_reason": (
                    f"Near-duplicate of killed/parked/survivor entry: {km['name']} "
                    f"(score {kscore:.2f}). Original: {km['kill_reason']}"
                ),
                "improved_version": (
                    "[fix: killed-list] Change the decision to a record this killed entry "
                    "does not hold, and name a payer that entry does not sell to."
                ),
                "method": cand.method, "session": cand.session,
                "tam": cand.tam(), "notes": cand.notes,
            })
            continue
        res = evaluate(cand, cfg["gates"], killed_match=None)
        if not res.passed:
            stats["gate_killed"] += 1
            for g in res.failed_gates:
                gate_counts[g] = gate_counts.get(g, 0) + 1
            child = cross_breed(cand, cand, cand.session)
            killed_log.append({
                "name": cand.name, "verdict": "KILLED",
                "kill_reason": res.kill_reason,
                "improved_version": res.improved_version,
                "improved_child": child.name,
                "failed_gates": res.failed_gates,
                "method": cand.method, "session": cand.session,
                "tam": cand.tam(), "notes": cand.notes,
                "payer": cand.payer, "price": cand.price_per_month, "buyers": cand.buyers,
            })
            continue
        survivors.append({
            "candidate": cand, "score": res.score,
            "method": cand.method, "session": cand.session,
            "novelty_flag": row.get("novelty_flag", ""),
            "notes": cand.notes,
        })

    if survivors:
        pool = [s["candidate"] for s in survivors]
        ranked = run_paired_tournament(pool, rounds=max(2, cfg["sampler"]["elo_rounds"]), seed=0)
        order = {id(c): i for i, c in enumerate(ranked)}
        survivors.sort(key=lambda s: order[id(s["candidate"])])

    # DPP / qVS on gate-passing survivors only. Hash embeddings, stdlib.
    qualities = [s["score"] for s in survivors]
    embeddings = [embedding_from_text(s["candidate"].text(), dim=16) for s in survivors]
    dpp_idx = dpp_shortlist(qualities, embeddings, k=min(10, len(survivors)), theta=0.7) if survivors else []
    top_idx = top_k_by_quality(qualities, min(10, len(survivors))) if survivors else []
    qvs_dpp = quality_weighted_vendi(
        [qualities[i] for i in dpp_idx], [embeddings[i] for i in dpp_idx]
    ) if dpp_idx else 0.0
    qvs_top = quality_weighted_vendi(
        [qualities[i] for i in top_idx], [embeddings[i] for i in top_idx]
    ) if top_idx else 0.0

    def tam_line(c: Candidate) -> str:
        t = c.tam()
        if not t:
            return "- price/TAM: not stated\n"
        return (
            f"- price: ${c.price_per_month}/mo x {c.buyers} buyers x 12"
            f" = TAM ${t:,.0f}/yr\n"
        )

    lines = [
        "# Survivors\n\n",
        "Brain: Cursor built-in model. Backend: none. Spend: $0. No API key used.\n\n",
        "Verification status for every row below: **not_run**. ",
        "These rows passed the 10 payer-first gates in `idea_gen/evaluator.py`. ",
        "They are **gate-passing only**, not verified. ",
        "No patent registry, no sourced unit-economics check, no prepay test.\n\n",
        "Up to par still requires, separately, genuine novelty and economic value. ",
        "A `novelty_flag` is this model's caution, not a registry result. ",
        "A flagged row can pass the gates and still fail up-to-par.\n\n",
        f"AutoTRIZ cell used for session 4: improving index {_IMP}, worsening index {_WOR}, ",
        f"principles from `data/triz_matrix.json`: {_TRIZ} ",
        f"({', '.join(f'P{_TRIZ[i]} {_PR[_TRIZ[i]]}' for i in range(3))}). ",
        "No principle id was invented.\n\n",
        f"DPP shortlist k={len(dpp_idx)} qVS={qvs_dpp:.3f}. ",
        f"Top-k by gate score qVS={qvs_top:.3f}. ",
        "Embeddings are `embedding_from_text` dim 16. Tournament judge is the local stub.\n\n",
    ]
    if not survivors:
        lines.append("none — every candidate was deduped, killed-list blocked, or gate-killed.\n")
    for s in survivors:
        c = s["candidate"]
        lines.append(f"## {c.name}\n\n")
        lines.append(f"- verification: not_run (gate-passing only, not verified)\n")
        lines.append(f"- payer: {c.payer}\n- decision: {c.decision}\n")
        lines.append(f"- mechanism: {c.mechanism} | payer decision: {c.payer_decision}\n")
        lines.append(tam_line(c))
        lines.append(f"- incumbent: {c.incumbent or 'NOT STATED'}\n")
        lines.append(f"- free alternative: {c.free_alternative or 'NOT STATED'}\n")
        lines.append(f"- data source: {c.data_source or 'NOT STATED'}\n")
        lines.append(f"- aha: {c.aha or 'NOT STATED'}\n")
        lines.append(f"- kill test: {c.kill_test or 'NOT STATED'}\n")
        lines.append(
            f"- gate score: {s['score']}/10 | Elo: {c.elo:.0f} "
            f"| method: {s['method']} | session: {s['session']}\n"
        )
        if s["novelty_flag"]:
            lines.append(f"- novelty_flag (model caution, not a gate): {s['novelty_flag']}\n")
        lines.append(f"- notes: {s['notes']}\n\n")

    klines = ["# Killed (with kill-plus-improve)\n\n",
              "Every kill has one sentence and an improved version aimed at that reason.\n\n"]
    for k in killed_log:
        klines.append(f"## {k['name']} — {k['verdict']}\n\n")
        klines.append(f"- kill reason: {k['kill_reason']}\n")
        klines.append(f"- improved version: {k.get('improved_version') or ''}\n")
        if k.get("improved_child"):
            klines.append(f"- improved child queued: {k['improved_child']}\n")
        if k.get("failed_gates"):
            klines.append(f"- failed gates: {', '.join(k['failed_gates'])}\n")
        if k.get("tam"):
            klines.append(f"- stated TAM: ${k['tam']:,.0f}/yr\n")
        klines.append(f"- method: {k.get('method')} | session: {k.get('session')}\n")
        if k.get("notes"):
            klines.append(f"- notes: {k['notes']}\n")
        klines.append("\n")

    with open(os.path.join(out_dir, "survivors.md"), "w", encoding="utf-8") as f:
        f.write("".join(lines))
    with open(os.path.join(out_dir, "killed.md"), "w", encoding="utf-8") as f:
        f.write("".join(klines))

    summary = {
        "date": "2026-12-08",
        "brain": "cursor-builtin",
        "spend_usd": 0,
        "api_keys_used": False,
        "sessions": 10,
        "generated": stats["generated"],
        "survivors_gate_passing": len(survivors),
        "verification": "not_run",
        "killed": len(killed_log),
        "stats": stats,
        "gate_fail_counts_first_and_additional": gate_counts,
        "killed_list_entries": len(killed.entries),
        "triz_cell": {"improving": _IMP, "worsening": _WOR, "principles": _TRIZ},
        "qvs_dpp_shortlist": qvs_dpp,
        "qvs_top_k_quality": qvs_top,
        "dpp_names": [survivors[i]["candidate"].name for i in dpp_idx],
        "survivor_names": [
            {
                "name": s["candidate"].name,
                "payer": s["candidate"].payer,
                "price_per_month": s["candidate"].price_per_month,
                "buyers": s["candidate"].buyers,
                "tam": s["candidate"].tam(),
                "elo": s["candidate"].elo,
                "novelty_flag": s["novelty_flag"],
                "method": s["method"],
            }
            for s in survivors
        ],
    }
    with open(os.path.join(out_dir, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=1)
    print(json.dumps({k: summary[k] for k in (
        "generated", "survivors_gate_passing", "killed", "stats",
        "gate_fail_counts_first_and_additional", "qvs_dpp_shortlist", "qvs_top_k_quality",
    )}, indent=1))
    print("--- survivors ---")
    for s in survivors:
        c = s["candidate"]
        flag = " FLAG" if s["novelty_flag"] else ""
        print(f"{c.elo:.0f} ${c.tam():,.0f} {c.name}{flag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
