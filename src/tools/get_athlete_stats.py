import os

import pydantic

from strava_client import client


class GetAthleteStatsInput(pydantic.BaseModel):
    athlete_id: int = pydantic.Field(description="The numeric ID of the athlete")


def get_athlete_stats(athlete_id: int) -> dict:
    """Fetches activity statistics for a specific athlete."""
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
        stats = client.get_athlete_stats(token, athlete_id)

        stats_parts = [
            f"Stats for Athlete ID: {athlete_id}",
            "",
            "Recent Run Totals:",
            f"  Count: {stats.recent_run_totals.count}",
            f"  Distance: {stats.recent_run_totals.distance}m",
            f"  Moving Time: {stats.recent_run_totals.moving_time}s",
            "",
            "Recent Ride Totals:",
            f"  Count: {stats.recent_ride_totals.count}",
            f"  Distance: {stats.recent_ride_totals.distance}m",
            f"  Moving Time: {stats.recent_ride_totals.moving_time}s",
            "",
            "Recent Swim Totals:",
            f"  Count: {stats.recent_swim_totals.count}",
            f"  Distance: {stats.recent_swim_totals.distance}m",
            f"  Moving Time: {stats.recent_swim_totals.moving_time}s",
            "",
            "YTD Run Totals:",
            f"  Count: {stats.ytd_run_totals.count}",
            f"  Distance: {stats.ytd_run_totals.distance}m",
            f"  Elevation Gain: {stats.ytd_run_totals.elevation_gain}m",
        ]

        return {"content": [{"type": "text", "text": "\n".join(stats_parts)}]}

    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"API Error: {str(e)}"}],
            "isError": True,
        }


TOOL = {
    "name": "get-athlete-stats",
    "description": "Fetches activity statistics for a specific athlete, including recent run, ride, and swim totals.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "athlete_id": {"type": "integer", "description": "The numeric ID of the athlete"},
        },
        "required": ["athlete_id"],
    },
    "execute": lambda args: get_athlete_stats(**args),
}
