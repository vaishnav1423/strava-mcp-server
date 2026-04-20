import os

import pydantic

from strava_client import client


class GetActivityLapsInput(pydantic.BaseModel):
    activity_id: int = pydantic.Field(description="The numeric ID of the activity")


def get_activity_laps(activity_id: int) -> dict:
    """Retrieves the laps for a specific activity."""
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
        laps = client.get_activity_laps(token, activity_id)

        if not laps:
            return {"content": [{"type": "text", "text": "No laps found for this activity."}]}

        lap_parts = [f"Laps for activity {activity_id}:"]
        for lap in laps:
            lap_parts.append(f"  - {lap.name} (Lap {lap.lap_index})")
            lap_parts.append(f"    Time: {lap.elapsed_time}s, Distance: {lap.distance}m")

        return {"content": [{"type": "text", "text": "\n".join(lap_parts)}]}

    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"API Error: {str(e)}"}],
            "isError": True,
        }


TOOL = {
    "name": "get-activity-laps",
    "description": "Retrieves the laps for a specific activity.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "activity_id": {"type": "integer", "description": "The numeric ID of the activity"},
        },
        "required": ["activity_id"],
    },
    "execute": lambda args: get_activity_laps(**args),
}
