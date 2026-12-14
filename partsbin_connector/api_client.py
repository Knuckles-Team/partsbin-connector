"""The Partsbin API operations, generated from the connector brief.

The SDK serves one MCP tool per public method, one prefix per upstream. The HTTP
verb in each docstring sets the tool's risk class: GET is read-only, PUT and POST
write, DELETE is destructive and asks the caller to confirm.
"""

from typing import Any

import httpx
from scion_sdk.exceptions import RefusalError


def _compact(values: dict[str, Any]) -> dict[str, Any]:
    """The arguments the caller set; an unset optional argument is not sent."""
    return {key: value for key, value in values.items() if value is not None}


def _result(response: Any) -> dict[str, Any]:
    """The decoded body, or an empty object for a reply with no body."""
    return response.json() if getattr(response, "content", b"") else {}


def _send(call: Any, *args: Any, **kwargs: Any) -> dict[str, Any]:
    """One request: transport failures and error replies become the typed refusals."""
    try:
        response = call(*args, **kwargs)
    except httpx.TimeoutException:
        raise RefusalError("TIMEOUT", "the call exceeded its bound") from None
    except httpx.RequestError:
        raise RefusalError(
            "UPSTREAM_UNAVAILABLE", "the upstream is unreachable"
        ) from None
    if response.status_code == 429:
        raise RefusalError("RATE_LIMITED", "the upstream rate limited the call")
    if response.status_code in (401, 403):
        raise RefusalError("AUTH_FAILED", "the upstream refused the credential")
    if response.status_code == 404:
        raise RefusalError("NOT_FOUND", "no record has the id")
    if response.status_code in (400, 422):
        raise RefusalError("INVALID_ARGUMENT", "the upstream refused the arguments")
    return _result(response)


class DigikeyApi:
    """One method per Partsbin Digikey API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def product_search(
        self, keywords: str | None = None, maximum_results: int | None = None
    ) -> dict[str, Any]:
        """POST /products/v4/search: Product Information V4 search by keyword, manufacturer or category. UNVERIFIED request body: the route answers with a typed 400 (route exists) but the vendor do."""
        return _send(
            self._http.post,
            "/products/v4/search",
            json=_compact({"Keywords": keywords, "MaximumResults": maximum_results}),
        )


class MouserApi:
    """One method per Partsbin Mouser API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def keyword_search(self, search_by_word: dict[str, Any]) -> dict[str, Any]:
        """POST /api/v1/search/keyword: Mouser Search API keyword search. UNVERIFIED request body: the route answers with a typed 200 field-validation error (route exists) but the vendor docs page was."""
        return _send(
            self._http.post,
            "/api/v1/search/keyword",
            json=_compact({"SearchByWord": search_by_word}),
        )
