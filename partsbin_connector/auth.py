"""The place each Partsbin upstream client is declared, from SDK components."""

from scion_sdk.auth.declare import Bearer, client_factory

from .api_client import DigikeyApi, MouserApi

# Auth scheme, TLS profile, delegation, retries and credential rotation are SDK
# components. Swap a scheme — `Bearer`, `NoAuth`, `ApiKey`, `Basic`,
# `ClientCredentials`, `RefreshToken` or `SessionLogin` — to match the API.

_digikey_http = client_factory(
    url_env="PARTSBIN_DIGIKEY_BASE_URL",
    auth=Bearer(env="PARTSBIN_DIGIKEY_TOKEN"),
    tls="digikey",
    delegation=True,
)

_mouser_http = client_factory(
    url_env="PARTSBIN_MOUSER_BASE_URL",
    auth=Bearer(env="PARTSBIN_MOUSER_TOKEN"),
    tls="mouser",
    delegation=True,
)


def get_digikey_client() -> DigikeyApi:
    """Return the digikey client over the SDK-governed HTTP client."""
    return DigikeyApi(_digikey_http())


def get_mouser_client() -> MouserApi:
    """Return the mouser client over the SDK-governed HTTP client."""
    return MouserApi(_mouser_http())
