import os

import pydantic

from strava_client import client


class GetSegmentEffortInput(pydantic.BaseModel):
    effort_id: int = pydantic.Field(description="The numeric ID of the segment effort")


def get_segment_effort(effort_id: int) -> dict:
    """Fetches detailed information about a specific segment effort."""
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
        effort = client.get_segment_effort(token, effort_id)

        details = [
            f"Segment Effort (ID: {effort.id})",
            f"Segment: {effort.name}",
            f"Time: {effort.elapsed_time}s (Moving: {effort.moving_time}s)",
            f"Distance: {effort.distance}m",
            f"Date: {effort.start_date_local.strftime('%Y-%m-%d %H:%M:%S') if effort.start_date_local else 'N/A'}",
        ]

        if effort.average_heartrate:
            details.append(f"Average Heartrate: {effort.average_heartrate} bpm")
        if effort.max_heartrate:
            details.append(f"Max Heartrate: {effort.max_heartrate} bpm")
        if effort.kom_rank:
            details.append(f"KOM Rank: {effort.kom_rank}")
        if effort.pr_rank:
            details.append(f"PR Rank: {effort.pr_rank}")

        return {"content": [{"type": "text", "text": "\n".join(details)}]}

    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"API Error: {str(e)}"}],
            "isError": True,
        }


TOOL = {
    "name": "get-segment-effort",
    "description": "Fetches detailed information about a specific segment effort by its ID.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "effort_id": {"type": "integer", "description": "The numeric ID of the segment effort"},
        },
        "required": ["effort_id"],
    },
    "execute": lambda args: get_segment_effort(**args),
}
