import os

from strava_client import client


def list_starred_segments() -> dict:
    """Lists the segments starred by the authenticated athlete."""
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
        segments = client.list_starred_segments(token)

        if not segments:
            return {"content": [{"type": "text", "text": "No starred segments found."}]}

        segment_parts = ["Starred segments:"]
        for seg in segments:
            segment_parts.append(f"  - {seg.name} ({seg.activity_type})")
            segment_parts.append(f"    Distance: {seg.distance}m, Avg Grade: {seg.average_grade}%")

        return {"content": [{"type": "text", "text": "\n".join(segment_parts)}]}

    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"API Error: {str(e)}"}],
            "isError": True,
        }


TOOL = {
    "name": "list-starred-segments",
    "description": "Lists the segments starred by the authenticated athlete.",
    "inputSchema": {},
    "execute": list_starred_segments,
}
