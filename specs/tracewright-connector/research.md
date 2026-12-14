# CONN-TRACEWRIGHT-CONNECTOR — Research

Governing spec: [spec.md](spec.md). Plan: [plan.md](plan.md).

## Grounding

- Entry point: `tracewright_connector/__init__.py:8` declares the SDK `Connector` over the brief's clients, one prefix per upstream.
- Caller: each served tool calls `tracewright_connector/api_client.py:61` (the brief's vectors).
- Guard: `tracewright_connector/api_client.py:18` refuses an empty argument before any run.
- Client: `tracewright_connector/auth.py:6` returns the client; the command and the run bound are settings read per call.
- Contract: `tracewright_connector/connector_contracts.py:9` re-exports the served tuples; the declarations live one module per resource in `tracewright_connector/contracts/`, each step declaring the refusals its call can produce.
- Source declaration: `tracewright_connector/connector_sources.py:7` holds one declared source per vector.
- Ontology: `tracewright_connector/ontology/tracewright.ttl:10` declares the record classes with their catalog parents and the join properties.
- Tests: `tests/test_api_client.py:22` binds row `CONN-TRACEWRIGHT-CONNECTOR-R001`.
- Existing rows: `CONN-TRACEWRIGHT-CONNECTOR-R001`, `CONN-TRACEWRIGHT-CONNECTOR-R002`, `CONN-TRACEWRIGHT-CONNECTOR-R003` in [requirements.md](requirements.md).
- Test of the guard: `tests/test_api_client.py:145` binds row `CONN-TRACEWRIGHT-CONNECTOR-R002`.
- Refusals: `tests/test_api_client.py:137` binds row `CONN-TRACEWRIGHT-CONNECTOR-R002` over every contract step.
- Join test: `tests/test_ontology.py:30` binds row `CONN-TRACEWRIGHT-CONNECTOR-R003`.
- Cross-repo row: `SCION-CONNECTOR-CONTROL-R019.1` (the SDK components the connector builds on).

## Assumptions

- A-1: The command, its vectors and their argument templates come from the connector brief. Status: decided D-1. Decision: every run is a bounded subprocess the brief's arguments build.
- A-2: The vectors are the brief's real ones. Status: decided D-2. Decision: extend the vectors and the rows in the same change.
- A-3: An empty argument is the one input the connector guards. Status: resolved-by-fact `tracewright_connector/api_client.py:18`. Decision: guard that one input and let the executable refuse the rest.

## Gap sweep

- crud: `CONN-TRACEWRIGHT-CONNECTOR-R001`
- consumers: `CONN-TRACEWRIGHT-CONNECTOR-R001`
- config: n/a: the command and the run bound are settings read per call
- docs: n/a: README and packaged skills describe the tools; no row owns prose
- observability: n/a: the SDK serve path owns trace events and metrics for every tool
- security-privacy: `CONN-TRACEWRIGHT-CONNECTOR-R002`
- performance: n/a: one bounded subprocess per call
- deploy: n/a: the SDK and pipelines own images and rendering
- non-goals: `CONN-TRACEWRIGHT-CONNECTOR-R001`

## Contradictions

- same-repo: none found against the rows of this repository
- cross-repo-index: none found with `pipelines-hook spec-id-index`; re-run it once the index is available
- constitution: none found
- ecosystem-boundaries: none found; the connector owns calls and mappings only

## Decisions

- D-1: The brief names the recipe; the generated methods build each request or run from the brief's templates.
- D-2: The generated operations are the brief's; the connector author extends the rows in the same change.
- D-3: The fleet joins are stated in the spec and the join properties are declared in the ontology.

## Alternatives

- One generic tool with a command argument. Rejected: each vector is its own tool so the argument schema is typed and the run bounded per vector.
- A hand-written subprocess runner in the connector body. Rejected: the vector templates stay data the brief declares; the bound and the sandbox are the one `_run` helper.
- Declare the join classes in another connector's pack. Rejected: the fleet joins classes through the catalog parents and the join properties this pack declares.

## Review

- Author: the scaffold, from the sample operations; the authoring agent replaces this line with its own name
- Reviewer: pending. A different agent must run `spec-red-team`, replace this line with its own name and close every finding it records; the scaffold never claims a review happened

## Open items

- `fab_quote` (the quote and turnaround read of `CONN-TRACEWRIGHT-CONNECTOR-R004`) is not served. No public quote API needs no key: the fabricator quoting interfaces found are partner-only, need an approved account key, and publish no request or response shape outside the partner programme. A fixture recorded without a documented shape would invent fields. The vector waits for a documented quoting interface; it then needs a `kind: mixed` brief with a keyed upstream that refuses cleanly when its key is unset.
