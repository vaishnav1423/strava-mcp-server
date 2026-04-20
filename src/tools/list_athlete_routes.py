import os

import pydantic

from strava_client import client


class ListAthleteRoutesInput(pydantic.BaseModel):
    page: int = pydantic.Field(default=1, description="Page number")
    per_page: int = pydantic.Field(default=30, description="Number of items per page")


def list_athlete_routes(page: int = 1, per_page: int = 30) -> dict:
    """Lists routes created by the authenticated athlete."""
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
        routes = client.list_athlete_routes(token, page, per_page)

        if not routes:
            return {"content": [{"type": "text", "text": "No routes found."}]}

        route_parts = ["Routes:"]
        for route in routes:
            route_parts.append(f"  - {route.name}")
            route_parts.append(
                f"    Distance: {route.distance}m, Elevation: {route.elevation_gain or 'N/A'}m"
            )

        return {"content": [{"type": "text", "text": "\n".join(route_parts)}]}

    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"API Error: {str(e)}"}],
            "isError": True,
        }


TOOL = {
    "name": "list-athlete-routes",
    "description": "Lists routes created by the authenticated athlete.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "page": {"type": "integer", "description": "Page number", "default": 1},
            "per_page": {
                "type": "integer",
                "description": "Number of items per page",
                "default": 30,
            },
        },
    },
    "execute": lambda args: list_athlete_routes(**args),
}
