"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

MOUSER_API_CONTRACTS = (
    ToolUseContract(
        "mouser-api",
        (
            ToolStep(
                "mouser_keyword_search",
                params=("search_by_word",),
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
MOUSER_API_LINKS = (
    SurfaceLink(
        "mouser-api",
        tools=("mouser_keyword_search",),
        prompts=("partsbin-operator", "partsbin-steward"),
        skills=("partsbin-operations",),
    ),
)
