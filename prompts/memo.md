# MeMo (Mental Modeling)

Build an explicit mental model of {domain} before generating ideas, and keep
it in the answer:

- ENTITIES: the payer, the counterparty, the regulator/insurer/auditor, the
  record-keeper, the platform that touches the transaction.
- FLOWS: money, records, liability — who pays whom, who holds what record,
  who is liable when the record is wrong or missing.
- CLOCKS: every deadline, renewal, audit, and enforcement window, with dates.
- FAILURE MODES: what happens when each flow breaks (fine, lost contract,
  denied claim, failed audit) and who pays for the failure.

Then generate candidates ONLY at the points where a flow breaks and the
failure cost lands on a payer who can sign. Each candidate: payer, decision,
price, repeat rate, incumbent, free alternative, data source, aha.

If the model shows one platform holds the whole record AND is the
counterparty in any dispute, the seat is owned — record that as the kill and
generate nothing for that sub-domain.
