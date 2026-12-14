"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

DIGIKEY_PRODUCTS_CONTRACTS = (
    ToolUseContract(
        "digikey-products",
        (
            ToolStep(
                "digikey_product_search",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("AUTH_FAILED", "the upstream refused the credential"),
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
DIGIKEY_PRODUCTS_LINKS = (
    SurfaceLink(
        "digikey-products",
        tools=("digikey_product_search",),
        prompts=("partsbin-operator", "partsbin-steward"),
        skills=("partsbin-operations",),
    ),
)
