import os

import pydantic

from strava_client import client


class GetActivityStreamsInput(pydantic.BaseModel):
    activity_id: int = pydantic.Field(description="The numeric ID of the activity")
    keys: str = pydantic.Field(
        default="time,distance,latlng,altitude,heartrate,cadence,watts,moving",
        description="Comma-separated list of stream types",
    )
    key_by_type: bool = pydantic.Field(default=True, description="Get stream by type")


def get_activity_streams(
    activity_id: int,
    keys: str = "time,distance,latlng,altitude,heartrate,cadence,watts,moving",
    key_by_type: bool = True,
) -> dict:
    """Fetches streams for a specific activity."""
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
        response = client.session.get(
            f"{client.base_url}/activities/{activity_id}/streams",
            headers={"Authorization": f"Bearer {token}"},
            params={"keys": keys, "key_by_type": key_by_type},
        )
        response.raise_for_status()
        streams = response.json()

        stream_types = list(streams.keys()) if streams else []
        return {
            "content": [
                {
                    "type": "text",
                    "text": f"Streams available for activity {activity_id}: {', '.join(stream_types)}",
                }
            ]
        }

    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"API Error: {str(e)}"}],
            "isError": True,
        }


TOOL = {
    "name": "get-activity-streams",
    "description": "Fetches streams for a specific activity.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "activity_id": {"type": "integer", "description": "The numeric ID of the activity"},
            "keys": {
                "type": "string",
                "description": "Comma-separated list of stream types",
                "default": "time,distance,latlng,altitude,heartrate,cadence,watts,moving",
            },
            "key_by_type": {
                "type": "boolean",
                "description": "Get stream by type",
                "default": True,
            },
        },
        "required": ["activity_id"],
    },
    "execute": lambda args: get_activity_streams(**args),
}
