# CONN-PARTSBIN-CONNECTOR — Partsbin connector

Owner: partsbin-connector.

## Outcome

The Partsbin connector serves one MCP tool per brief operation and states the fleet joins.

## Scope

In scope: the operations, source mappings, prompts, skills, ontology and fleet joins of Partsbin.
Out of scope: server start, tests of SDK behavior, version files, container files and gates (the SDK and pipelines own them).

## Why a new spec

No spec in this repository owns the Partsbin operations.

## User Scenarios & Testing

### User Story 1 - Call a tool (Priority: P1)

An operator calls a served Partsbin tool.

**Acceptance Scenarios**:

1. **Given** a valid call, **When** the tool runs, **Then** the tool sends its one request through the sdk client and returns the decoded body.

### User Story 2 - Every refusal is declared and produced (Priority: P1)

A caller makes the call the row refuses: when a caller invokes a tool and the call fails: an empty id, a refused argument, a refused credential, a rate limit, a timeout or an unreachable upstream.

**Acceptance Scenarios**:

1. **Given** that call, **When** the tool runs, **Then** The call refuses with the typed code the contracts declare, never as a swallowed result or a raw exception.

### Edge Cases

- An empty id refuses before any request is sent.
- A provider error reaches the caller as the SDK error, never as a swallowed result.

## Assumptions

- The Partsbin upstreams stay reachable at the configured base URLs.
- The SDK keeps owning transport, authentication, TLS and retries.
- The operations are the brief's real ones; extending them extends the rows in the same change.

## Cross-connector use cases

The Partsbin record classes join with the classes other fleet connectors serve
through the identities below. Each competency question joins this connector's classes
with the classes served by at least two other fleet connectors.

### CQ-1 Do the BOM lines of the tracewright schematic exist in partsbin with stock and lifecycle, and do they match the firmwright board targets?

- Join keys: BOM part numbers to Digi-Key and Mouser part numbers
- OWL: DigiKeyPart bomLinePart core:Device; MouserPart cataloguePart core:Device
- SHACL: every catalogue part carries lifecycle and stock state; every BOM line resolves
- UQL: SELECT ?p ?s WHERE { ?p a pb:DigiKeyPart ; pb:bomLinePart ?d }

The join properties the ontology declares for this question:

- `:bomLinePart` joins `:DigiKeyPart` onto the declared core class `core:SupplyChainItem`.
- `:cataloguePart` joins `:MouserPart` onto the declared core class `core:SupplyChainItem`.

### CQ-2 Which part identities does partsbin share with concordance and the tracewright designs that name them?

- Join keys: manufacturer part numbers and Digi-Key/Mouser keys to concordance QIDs
- OWL: DigiKeyPart partIdentity core:IdentityGroup; MouserPart partIdentity core:IdentityGroup
- SHACL: every part resolves to an identity group
- UQL: SELECT ?p ?id WHERE { ?p a pb:DigiKeyPart ; pb:partIdentity ?id }

The join properties the ontology declares for this question:

- `:partIdentity` joins `:DigiKeyPart` onto the declared core class `core:IdentityGroup`.
- `:mouserPartIdentity` joins `:MouserPart` onto the declared core class `core:IdentityGroup`.

### CQ-3 Which firmware boards and part orders correspond to the components partsbin lists and concordance identifies?

- Join keys: board part references to catalogue parts and orders
- OWL: MouserPart boardPart core:Device
- SHACL: every board part reference resolves to a catalogue part
- UQL: SELECT ?p WHERE { ?p a pb:MouserPart ; pb:boardPart ?d }

The join properties the ontology declares for this question:

- `:boardPart` joins `:MouserPart` onto the declared core class `core:SupplyChainItem`.
