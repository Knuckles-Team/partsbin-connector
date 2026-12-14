"""The data locations of the surface: one per declared source."""

from scion_sdk.surface_contracts import DataLocation

LOCATIONS = (
    DataLocation(
        "digikey_digi_key_part",
        ("DigiKeyPart",),
        "PARTSBIN_DIGIKEY_BASE_URL",
        "digikey_product_search",
        federation_key="id",
    ),
    DataLocation(
        "mouser_mouser_part",
        ("MouserPart",),
        "PARTSBIN_MOUSER_BASE_URL",
        "mouser_keyword_search",
        federation_key="id",
    ),
)
