import os

import pydantic

from strava_client import client


class GetRecentActivitiesInput(pydantic.BaseModel):
    per_page: int = pydantic.Field(
        default=30, description="Number of activities to retrieve (default: 30)"
    )


def get_recent_activities(per_page: int = 30) -> dict:
    """Fetches the most recent activities for the authenticated athlete."""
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
        activities = client.get_recent_activities(token, per_page)

        if not activities:
            return {"content": [{"type": "text", "text": "No recent activities found."}]}

        content_items = []
        for activity in activities:
            date_str = activity.get("start_date", "N/A")
            if date_str != "N/A":
                date_str = date_str[:10]
            distance_str = f"{activity.get('distance', 0)}m"
            content_items.append(
                {
                    "type": "text",
                    "text": f"{activity.get('name', 'N/A')} (ID: {activity.get('id', 'N/A')}) — {distance_str} on {date_str}",
                }
            )

        return {"content": content_items}

    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"API Error: {str(e)}"}],
            "isError": True,
        }


TOOL = {
    "name": "get-recent-activities",
    "description": "Fetches the most recent activities for the authenticated athlete.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "per_page": {
                "type": "integer",
                "description": "Number of activities to retrieve (default: 30)",
                "default": 30,
            },
        },
    },
    "execute": lambda args: get_recent_activities(**args),
}
