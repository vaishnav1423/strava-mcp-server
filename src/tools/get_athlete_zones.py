import os

from strava_client import client


def get_athlete_zones() -> dict:
    """Fetches the authenticated athlete's zones."""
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
        zones = client.get_athlete_zones(token)

        zone_parts = ["Athlete Zones:"]

        if zones.heart_rate:
            zone_parts.append("Heart Rate Zones:")
            for i, z in enumerate(zones.heart_rate.zones, 1):
                zone_parts.append(f"  Zone {i}: {z.min} - {z.max or 'max'}")

        if zones.power:
            zone_parts.append("Power Zones:")
            for i, z in enumerate(zones.power.zones, 1):
                zone_parts.append(f"  Zone {i}: {z.min} - {z.max or 'max'}")

        return {"content": [{"type": "text", "text": "\n".join(zone_parts)}]}

    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"API Error: {str(e)}"}],
            "isError": True,
        }


TOOL = {
    "name": "get-athlete-zones",
    "description": "Fetches the authenticated athlete's zones.",
    "inputSchema": {},
    "execute": get_athlete_zones,
}
