import os

import pydantic

from strava_client import client


class GetActivityDetailsInput(pydantic.BaseModel):
    activity_id: int = pydantic.Field(description="The numeric ID of the activity")


def get_activity_details(activity_id: int) -> dict:
    """Fetches detailed information for a specific activity."""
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
        activity = client.get_activity_by_id(token, activity_id)

        details = [
            f"Activity: {activity.name} (ID: {activity.id})",
            f"Type: {activity.type} / {activity.sport_type}",
            f"Distance: {activity.distance or 'N/A'}m",
            f"Moving Time: {activity.moving_time or 'N/A'}s",
            f"Elapsed Time: {activity.elapsed_time}s",
            f"Total Elevation Gain: {activity.total_elevation_gain or 'N/A'}m",
            f"Start Date: {activity.start_date_local.strftime('%Y-%m-%d %H:%M:%S') if activity.start_date_local else 'N/A'}",
            f"Timezone: {activity.timezone}",
            f"Kudos: {activity.kudos_count}, Comments: {activity.comment_count}, Photos: {activity.photo_count}",
        ]

        if activity.average_speed:
            details.append(f"Average Speed: {activity.average_speed} m/s")
        if activity.max_speed:
            details.append(f"Max Speed: {activity.max_speed} m/s")
        if activity.has_heartrate:
            if activity.average_heartrate:
                details.append(f"Average Heartrate: {activity.average_heartrate} bpm")
            if activity.max_heartrate:
                details.append(f"Max Heartrate: {activity.max_heartrate} bpm")
        if activity.average_watts:
            details.append(f"Average Watts: {activity.average_watts}")
        if activity.calories:
            details.append(f"Calories: {activity.calories}")

        return {"content": [{"type": "text", "text": "\n".join(details)}]}

    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"API Error: {str(e)}"}],
            "isError": True,
        }


TOOL = {
    "name": "get-activity-details",
    "description": "Fetches detailed information for a specific activity by its ID.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "activity_id": {"type": "integer", "description": "The numeric ID of the activity"},
        },
        "required": ["activity_id"],
    },
    "execute": lambda args: get_activity_details(**args),
}
