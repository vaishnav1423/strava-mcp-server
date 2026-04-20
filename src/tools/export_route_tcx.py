import os

import pydantic

from strava_client import client


class ExportRouteTcxInput(pydantic.BaseModel):
    route_id: str = pydantic.Field(description="The ID of the route to export")


def export_route_tcx(route_id: str) -> dict:
    """Fetches the TCX data for a specific route."""
    token = os.getenv("STRAVA_ACCESS_TOKEN")

    if not token or token == "YOUR_STRAVA_ACCESS_TOKEN_HERE":
        return {
            "content": [
                {
                    "type": "text",
                    "text": "Configuration Error: STRAVA_ACCESS_TOKEN is missing or not set in the .env file.",
                }
            ],
            "isError": True,
        }

    try:
        tcx_data = client.export_route_tcx(token, route_id)
        return {
            "content": [
                {"type": "text", "text": f"TCX data for route {route_id}:\n{tcx_data[:500]}..."}
            ]
        }

    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"API Error: {str(e)}"}],
            "isError": True,
        }


TOOL = {
    "name": "export-route-tcx",
    "description": "Fetches the TCX data for a specific route.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "route_id": {"type": "string", "description": "The ID of the route to export"},
        },
        "required": ["route_id"],
    },
    "execute": lambda args: export_route_tcx(**args),
}
