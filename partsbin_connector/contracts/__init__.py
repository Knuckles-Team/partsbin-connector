"""The contracts package: the served tuples, assembled one resource at a time."""

from scion_sdk.surface_contracts import BusinessRole

from ._locations import LOCATIONS as LOCATIONS
from .digikey_products import DIGIKEY_PRODUCTS_CONTRACTS, DIGIKEY_PRODUCTS_LINKS
from .mouser_api import MOUSER_API_CONTRACTS, MOUSER_API_LINKS

CONTRACTS = (*DIGIKEY_PRODUCTS_CONTRACTS, *MOUSER_API_CONTRACTS)
LINKS = (*DIGIKEY_PRODUCTS_LINKS, *MOUSER_API_LINKS)
ROLES = (
    BusinessRole(
        "steward",
        tasks=("digikey-products", "mouser-api"),
    ),
)
