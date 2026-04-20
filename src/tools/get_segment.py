import os

import pydantic

from strava_client import client


class GetSegmentInput(pydantic.BaseModel):
    segment_id: int = pydantic.Field(description="The numeric ID of the segment")


def get_segment(segment_id: int) -> dict:
    """Fetches detailed information for a specific segment."""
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
        segment = client.get_segment_by_id(token, segment_id)

        details = [
            f"Segment: {segment.name} (ID: {segment.id})",
            f"Activity Type: {segment.activity_type}",
            f"Distance: {segment.distance}m",
            f"Average Grade: {segment.average_grade}%",
            f"Maximum Grade: {segment.maximum_grade}%",
        ]
        if segment.total_elevation_gain:
            details.append(f"Total Elevation Gain: {segment.total_elevation_gain}m")
        if segment.city or segment.state or segment.country:
            details.append(
                f"Location: {', '.join(filter(None, [segment.city, segment.state, segment.country]))}"
            )

        return {"content": [{"type": "text", "text": "\n".join(details)}]}

    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"API Error: {str(e)}"}],
            "isError": True,
        }


TOOL = {
    "name": "get-segment",
    "description": "Fetches detailed information for a specific segment by its ID.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "segment_id": {"type": "integer", "description": "The numeric ID of the segment"},
        },
        "required": ["segment_id"],
    },
    "execute": lambda args: get_segment(**args),
}
