# partsbin-connector

![PyPI - Version](https://img.shields.io/pypi/v/partsbin-connector)
![PyPI - License](https://img.shields.io/pypi/l/partsbin-connector)
![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/partsbin-connector)

> MCP connector for Partsbin.

## Overview

The connector serves the Partsbin API over MCP, one tool per operation, one prefix per upstream. The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the data-source declaration (`connector://resources`).

## Tools

The SDK serves one tool per operation, named `<prefix>_<method>`, one prefix per upstream. The HTTP verb sets the risk class: GET reads, PUT and POST write, DELETE asks for confirmation.

| Tool | What it does |
|---|---|
| `digikey_product_search` | Product Information V4 search by keyword, manufacturer or category. UNVERIFIED request body: the route answers with a typed 400 (route exists) but the vendor do |
| `mouser_keyword_search` | Mouser Search API keyword search. UNVERIFIED request body: the route answers with a typed 200 field-validation error (route exists) but the vendor docs page was |

## Data sources

Declared in `partsbin_connector/connector_sources.py` and served as `connector://resources`.

| Source | Tool | Record type |
|---|---|---|
| `digikey_digi_key_part` | `digikey_product_search` | `DigiKeyPart` |
| `mouser_mouser_part` | `mouser_keyword_search` | `MouserPart` |

## Installation

```bash
pip install partsbin-connector
partsbin-connector --transport stdio
```

For HTTP, `partsbin-connector --transport streamable-http --host 0.0.0.0 --port 8000`. The connector is also published as a container image by the shared release pipeline.

## Configuration

| Variable | Kind | Meaning |
|---|---|---|
| `PARTSBIN_DIGIKEY_BASE_URL` | Endpoint | The digikey API base URL. |
| `PARTSBIN_DIGIKEY_TOKEN` | Credential (server-side only) | The bearer token the SDK sends; replace the scheme in `auth.py` to match the provider. |
| `PARTSBIN_MOUSER_BASE_URL` | Endpoint | The mouser API base URL. |
| `PARTSBIN_MOUSER_TOKEN` | Credential (server-side only) | The bearer token the SDK sends; replace the scheme in `auth.py` to match the provider. |

Transport, auth, TLS profile, retries and credential rotation are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/partsbin-connector/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written. `specs/partsbin-connector/research.md` ends with a `Reviewer:` line that reads `pending` until a different agent has run the `spec-red-team` skill.

## Development

```bash
uv sync --all-extras
uv run pytest
uvx pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps (bump first, tag last).

## License

MIT. See `LICENSE`.
