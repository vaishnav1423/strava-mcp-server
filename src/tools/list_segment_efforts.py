import os

import pydantic

from strava_client import client


class ListSegmentEffortsInput(pydantic.BaseModel):
    segment_id: int = pydantic.Field(description="The numeric ID of the segment")
    start_date_local: str = pydantic.Field(default=None, description="Optional ISO 8601 start date")
    end_date_local: str = pydantic.Field(default=None, description="Optional ISO 8601 end date")
    per_page: int = pydantic.Field(default=None, description="Optional number of items per page")


def list_segment_efforts(
    segment_id: int, start_date_local: str = None, end_date_local: str = None, per_page: int = None
) -> dict:
    """Fetches a list of segment efforts for a given segment."""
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
        efforts = client.list_segment_efforts(
            token, segment_id, start_date_local, end_date_local, per_page
        )

        if not efforts:
            return {"content": [{"type": "text", "text": "No segment efforts found."}]}

        effort_parts = [f"Segment efforts for segment {segment_id}:"]
        for effort in efforts[:10]:
            effort_parts.append(f"  - {effort.name}")
            effort_parts.append(
                f"    Time: {effort.elapsed_time}s on {effort.start_date_local.strftime('%Y-%m-%d') if effort.start_date_local else 'N/A'}"
            )

        return {"content": [{"type": "text", "text": "\n".join(effort_parts)}]}

    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"API Error: {str(e)}"}],
            "isError": True,
        }


TOOL = {
    "name": "list-segment-efforts",
    "description": "Fetches a list of segment efforts for a given segment, filtered by date range for the authenticated athlete.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "segment_id": {"type": "integer", "description": "The numeric ID of the segment"},
            "start_date_local": {"type": "string", "description": "Optional ISO 8601 start date"},
            "end_date_local": {"type": "string", "description": "Optional ISO 8601 end date"},
            "per_page": {"type": "integer", "description": "Optional number of items per page"},
        },
        "required": ["segment_id"],
    },
    "execute": lambda args: list_segment_efforts(**args),
}
