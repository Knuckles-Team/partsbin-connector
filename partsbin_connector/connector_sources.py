"""Declared data sources: typed data the SDK reads with `load_declaration`."""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="digikey_product_search",
        source_id="digikey_digi_key_part",
        record_type="DigiKeyPart",
        id_field="id",
        ontology_class="DigiKeyPart",
        fields={"id": "id"},
    ),
    source_meta(
        tool="mouser_keyword_search",
        source_id="mouser_mouser_part",
        record_type="MouserPart",
        id_field="id",
        ontology_class="MouserPart",
        fields={"id": "id"},
    ),
)
