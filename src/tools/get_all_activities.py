import os

import pydantic

from strava_client import client


class GetAllActivitiesInput(pydantic.BaseModel):
    page: int = pydantic.Field(default=1, description="Page number")
    per_page: int = pydantic.Field(default=200, description="Number of items per page (max 200)")
    before: int = pydantic.Field(
        default=None, description="Epoch timestamp - activities before this time"
    )
    after: int = pydantic.Field(
        default=None, description="Epoch timestamp - activities after this time"
    )


def get_all_activities(
    page: int = 1, per_page: int = 200, before: int = None, after: int = None
) -> dict:
    """Fetches all activities for the authenticated athlete with pagination and date filtering."""
    token = os.getenv("STRAVA_ACCESS_TOKEN")

    if not token or token == "YOUR_STRAVA_ACCESS_TOKEN_HERE":
        return {
            "content": [
                {
                    "type": "text",
                    "text": "Configuration Error: STRAVA_ACCESS_TOKEN is missing or not set in .env file.",
                }
            ],
            "isError": True,
        }

    try:
        activities = client.get_all_activities(token, page, per_page, before, after)

        if not activities:
            return {"content": [{"type": "text", "text": "No activities found."}]}

        summary_parts = [f"Fetched {len(activities)} activities (page {page}):"]
        for activity in activities[:10]:
            date_str = (
                activity.get("start_date", "N/A")[:10] if activity.get("start_date") else "N/A"
            )
            summary_parts.append(
                f"  - {activity.get('name', 'N/A')} ({activity.get('distance', 0)}m) on {date_str}"
            )

        if len(activities) > 10:
            summary_parts.append(f"  ... and {len(activities) - 10} more")

        return {"content": [{"type": "text", "text": "\n".join(summary_parts)}]}

    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"API Error: {str(e)}"}],
            "isError": True,
        }


TOOL = {
    "name": "get-all-activities",
    "description": "Fetches all activities for the authenticated athlete with pagination and date filtering.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "page": {"type": "integer", "description": "Page number", "default": 1},
            "per_page": {
                "type": "integer",
                "description": "Number of items per page (max 200)",
                "default": 200,
            },
            "before": {
                "type": "integer",
                "description": "Epoch timestamp - activities before this time",
            },
            "after": {
                "type": "integer",
                "description": "Epoch timestamp - activities after this time",
            },
        },
    },
    "execute": lambda args: get_all_activities(**args),
}
