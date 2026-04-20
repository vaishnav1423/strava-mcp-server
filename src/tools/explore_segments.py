import os

import pydantic

from strava_client import client


class ExploreSegmentsInput(pydantic.BaseModel):
    bounds: str = pydantic.Field(
        description="String representing the latitudes and longitudes for the corners of the search map, latitude,longitude,latitude,longitude"
    )
    activity_type: str = pydantic.Field(
        default="running", description="Optional filter for activity type (running or riding)"
    )
    min_cat: int = pydantic.Field(
        default=None, description="Optional minimum climb category filter"
    )
    max_cat: int = pydantic.Field(
        default=None, description="Optional maximum climb category filter"
    )


def explore_segments(
    bounds: str, activity_type: str = "running", min_cat: int = None, max_cat: int = None
) -> dict:
    """Returns the top 10 segments matching a specified query."""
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
        result = client.explore_segments(token, bounds, activity_type, min_cat, max_cat)

        if not result.segments:
            return {
                "content": [{"type": "text", "text": "No segments found in the specified area."}]
            }

        segment_parts = ["Top segments in the area:"]
        for seg in result.segments[:10]:
            segment_parts.append(f"  - {seg.name}")
            segment_parts.append(f"    Distance: {seg.distance}m, Avg Grade: {seg.avg_grade}%")
            segment_parts.append(f"    Climb Category: {seg.climb_category_desc}")

        return {"content": [{"type": "text", "text": "\n".join(segment_parts)}]}

    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"API Error: {str(e)}"}],
            "isError": True,
        }


TOOL = {
    "name": "explore-segments",
    "description": "Returns the top 10 segments matching a specified query.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "bounds": {
                "type": "string",
                "description": "String representing the latitudes and longitudes for the corners of the search map, latitude,longitude,latitude,longitude",
            },
            "activity_type": {
                "type": "string",
                "description": "Optional filter for activity type (running or riding)",
                "default": "running",
            },
            "min_cat": {"type": "integer", "description": "Optional minimum climb category filter"},
            "max_cat": {"type": "integer", "description": "Optional maximum climb category filter"},
        },
        "required": ["bounds"],
    },
    "execute": lambda args: explore_segments(**args),
}
