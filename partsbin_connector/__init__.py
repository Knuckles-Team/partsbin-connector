"""MCP connector for Partsbin."""

from scion_sdk.connector import Connector

from .api_client import DigikeyApi, MouserApi
from .auth import get_digikey_client, get_mouser_client

connector = Connector(
    api=DigikeyApi,
    get_client=get_digikey_client,
    tool_prefix="digikey",
    verbose_targets=(
        {"client_cls": MouserApi, "get_client": get_mouser_client, "prefix": "mouser"},
    ),
    instructions="Operate Partsbin. Read before you change; confirm before you delete.",
)
