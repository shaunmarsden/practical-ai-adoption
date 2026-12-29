# Three offline enterprise workflow demonstrations

Run from the repository root with Python 3.10 or later and SQLite support. No packages, sign-in, model downloads or network are required.

```sh
python3 demonstrations/run.py
python3 demonstrations/run.py --review
python3 -m unittest discover -s demonstrations -v
```

All names, clauses, counts and bookings are invented. Each run creates three temporary SQLite databases, prints the local audit and removes the databases on exit. The [script](run.py) uses [fixtures](fixtures.json) and [workflow code](workflows.py). The default decision is a simulated rejection. With `--review` you can enter `approve` or `reject` as the simulated supervisor. Nothing is sent.

## 1. Contract desk - answer with a current clause

```text
Desk request -> allowed collection + plan + topic + current revision
             -> exactly one source | excerpt selector
             <- proposed index and quote | recheck rights and exact text
             -> source reference or withhold -> audit
```

Elm changed the notice period from seven days to fourteen. Old clauses and finance-only rebates must stay out of a desk response. The lookup returns the versioned record itself. Zero or multiple current matches stop before the selector. Missing and restricted matches produce the same status.

The bar marks an untrusted result boundary. The default selector copies a passage. To try another local adapter, pass a callable as the fourth argument to Lab.retrieve. It receives a tuple of authorised strings and returns a dictionary with exactly index and quote. Raise ValueError on parsing failure. The host checks both fields, the current record and permissions after selection. Run only trusted Python functions in this process. This is an adapter interface, not a sandbox or semantic search.

## 2. Warehouse - review a stock variance

```text
Counter -> item, recorded count, physical count, revision -> pending request
Supervisor | exact displayed request -> reject -> unchanged stock
                                    -> approve -> conditional stock update + audit
```

A count of ten lenses conflicts with twelve on the ledger. The counter cannot approve. A supervisor must confirm the exact recorded snapshot. A changed quantity or revision invalidates the proposal. A new count requires a new request. SQLite serialises the check and update. Repeating approval returns the existing outcome without applying a second correction. An invalid choice leaves the request awaiting review.

## 3. Visits desk - reserve a room and shuttle

```text
Planner -> visit ID and requested pair -> local journal
Dispatcher -> room unknown | rooms database -> room booked
           -> trip unknown | transport database -> complete
                              confirmed refusal -> cancel room -> cancelled
                              ambiguous receipt -> manual hold
```

Each service commits separately. A worker writes an uncertain state before calling a service. Both services keep a unique receipt per visit. A lost reply leaves the journal uncertain. On recovery look up the receipt and compare its value before moving forward. Only a definitive absence permits another attempt. The mock has immediate consistent reads. A real eventually consistent service would require stronger proof of absence. Cancellation is a separate business action, not a database rollback.

## Three-minute demonstration

1. Run the default command. Compare version 2 with the withdrawn clause. Point out that the rebate query reveals no amount.
2. Compare the rejected count of ten with stock still at twelve. Rerun with `--review` and approve. Check quantity ten and revision two. Ask what happens if the stock changes while the reviewer is reading.
3. Find trip_unknown in the audit. The remote booking succeeded before the timeout. Reopening the databases finds both receipts. Run the tests to see a fresh Python process recover without issuing a second booking and a different case cancel the room after refusal.

See [checks and limits](evidence.md) and the [frozen criteria](acceptance.md).
