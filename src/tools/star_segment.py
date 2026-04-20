import os

import pydantic

from strava_client import client


class StarSegmentInput(pydantic.BaseModel):
    segment_id: int = pydantic.Field(description="The numeric ID of the segment to star/unstar")
    starred: bool = pydantic.Field(
        description="Boolean indicating whether to star (true) or unstar (false) the segment"
    )


def star_segment(segment_id: int, starred: bool) -> dict:
    """Stars or unstars a segment for the authenticated athlete."""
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
        segment = client.star_segment(token, segment_id, starred)

        action = "starred" if starred else "unstarred"
        return {
            "content": [
                {
                    "type": "text",
                    "text": f"Segment {segment.name} (ID: {segment.id}) has been {action}.",
                }
            ]
        }

    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"API Error: {str(e)}"}],
            "isError": True,
        }


TOOL = {
    "name": "star-segment",
    "description": "Stars or unstars a segment for the authenticated athlete.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "segment_id": {
                "type": "integer",
                "description": "The numeric ID of the segment to star/unstar",
            },
            "starred": {
                "type": "boolean",
                "description": "Boolean indicating whether to star (true) or unstar (false) the segment",
            },
        },
        "required": ["segment_id", "starred"],
    },
    "execute": lambda args: star_segment(**args),
}
