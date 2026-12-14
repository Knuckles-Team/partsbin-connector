# CONN-PARTSBIN-CONNECTOR — Data model

The records below are the types this connector adds. The row that defines each type is `CONN-PARTSBIN-CONNECTOR-R001`; the classes and join properties are declared in the ontology block of `partsbin_connector/ontology/partsbin.ttl`.

## Record classes

- `DigiKeyPart` (Digi Key Part) rolls up onto `core:SupplyChainItem`, `core:Concept`.
  - Source `digikey_digi_key_part` read by `digikey_product_search`; the id is `id`; fields: `id` from `id`.
- `MouserPart` (Mouser Part) rolls up onto `core:SupplyChainItem`, `core:Concept`.
  - Source `mouser_mouser_part` read by `mouser_keyword_search`; the id is `id`; fields: `id` from `id`.

## Ontology

Join properties the ontology declares:

- `bomLinePart` joins `DigiKeyPart` onto the core class `SupplyChainItem`.
- `cataloguePart` joins `MouserPart` onto the core class `SupplyChainItem`.
- `partIdentity` joins `DigiKeyPart` onto the core class `IdentityGroup`.
- `mouserPartIdentity` joins `MouserPart` onto the core class `IdentityGroup`.
- `boardPart` joins `MouserPart` onto the core class `SupplyChainItem`.
