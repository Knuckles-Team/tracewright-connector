# CONN-TRACEWRIGHT-CONNECTOR — Test specification

| Test ID | Requirement | Proving test |
|---|---|---|
| T-001 | `CONN-TRACEWRIGHT-CONNECTOR-R001` | `tests/test_api_client.py::test_each_operation_calls_its_endpoint` |
| T-002 | `CONN-TRACEWRIGHT-CONNECTOR-R002` | `tests/test_api_client.py::test_an_empty_argument_refuses_before_the_run` |
| T-003 | `CONN-TRACEWRIGHT-CONNECTOR-R002` | `tests/test_api_client.py::test_every_contract_step_declares_its_refusals` |
| T-004 | `CONN-TRACEWRIGHT-CONNECTOR-R003` | `tests/test_ontology.py::test_the_join_properties_exist_with_core_ranges` |

SDK-generated behavior tests (fleet name, content, ontology, source, startup,
version) run from the SDK pytest plugin in any environment that installs it;
this repository copies none of them.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-TRACEWRIGHT-CONNECTOR-R001` | CONN-TRACEWRIGHT-CONNECTOR-R002 (an empty argument refuses before any run) | CONN-TRACEWRIGHT-CONNECTOR-R002 (a missing executable refuses with CLI_NOT_FOUND) | n/a: the tool holds no state | n/a: one run returns one result | n/a: each run is independent and the sandbox is cleaned | n/a: the `TRACEWRIGHT_TIMEOUT` setting bounds every run and an expired run is killed | n/a: the run holds no credential and the sandbox owns the files | n/a: the sandbox holds the run artifacts and the run cleans it |
| `CONN-TRACEWRIGHT-CONNECTOR-R002` | CONN-TRACEWRIGHT-CONNECTOR-R002 (the argument guard refuses the empty argument) | CONN-TRACEWRIGHT-CONNECTOR-R002 (CLI_NOT_FOUND refuses the missing executable) | n/a: the tool holds no state | n/a: a refusal returns its code and the sandbox is cleaned | n/a: each run is independent and the sandbox is cleaned | CONN-TRACEWRIGHT-CONNECTOR-R002 (an expired run is killed with TIMEOUT) | n/a: the run holds no credential | n/a: the codes are the connector's own |
| `CONN-TRACEWRIGHT-CONNECTOR-R003` | n/a: the ontology file takes no input | CONN-TRACEWRIGHT-CONNECTOR-R001 (the join properties name this connector's record classes) | n/a: the ontology file is static data | n/a: the ontology file loads whole | n/a: no I/O beyond a file read | n/a: the test reads one file | n/a: the ontology holds no credential or data | CONN-TRACEWRIGHT-CONNECTOR-R003 (a missing join property or a non-core range fails the test) |
| `CONN-TRACEWRIGHT-CONNECTOR-R004` | CONN-TRACEWRIGHT-CONNECTOR-R002 (the guards refuse the bad arguments before any request) | n/a: the SDK client owns the HTTP dependency | n/a: the tool holds no state | n/a: one request returns one reply | n/a: the SDK client owns retries and each tool call is independent | CONN-TRACEWRIGHT-CONNECTOR-R002 (the `_send` helper maps the timeout to TIMEOUT) | n/a: the SDK client sends the declared credential and the provider enforces access | n/a: the tools hold no stored data |

## Row test entries

- `CONN-TRACEWRIGHT-CONNECTOR-R004`: `tests/test_fabrication_vectors.py::test_fabrication_vectors_run_their_commands`: the fabrication check writes the board and the fabricator rule set into the sandbox, runs the design rules check on them and returns the report; `tests/test_fabrication_vectors.py::test_a_fabrication_check_without_its_inputs_refuses_before_the_run` refuses an empty input with INVALID_ARGUMENT. The quote vector (planned) is not yet served.
