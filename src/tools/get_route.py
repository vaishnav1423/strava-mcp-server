import os

import pydantic

from strava_client import client


class GetRouteInput(pydantic.BaseModel):
    route_id: str = pydantic.Field(description="The ID of the route to fetch")


def get_route(route_id: str) -> dict:
    """Fetches detailed information for a specific route."""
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
        route = client.get_route_by_id(token, route_id)

        details = [
            f"Route: {route.name} (ID: {route.id})",
            f"Distance: {route.distance}m",
            f"Elevation Gain: {route.elevation_gain or 'N/A'}m",
            f"Estimated Moving Time: {route.estimated_moving_time or 'N/A'}s",
            f"Private: {route.private}",
            f"Starred: {route.starred}",
        ]

        return {"content": [{"type": "text", "text": "\n".join(details)}]}

    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"API Error: {str(e)}"}],
            "isError": True,
        }


TOOL = {
    "name": "get-route",
    "description": "Fetches detailed information for a specific route by its ID.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "route_id": {"type": "string", "description": "The ID of the route to fetch"},
        },
        "required": ["route_id"],
    },
    "execute": lambda args: get_route(**args),
}
