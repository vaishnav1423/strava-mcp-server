import os

from strava_client import client


def list_athlete_clubs() -> dict:
    """Lists the clubs the authenticated athlete belongs to."""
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
        clubs = client.list_athlete_clubs(token)

        if not clubs:
            return {"content": [{"type": "text", "text": "No clubs found."}]}

        club_parts = [f"Clubs for authenticated athlete:"]
        for club in clubs:
            club_parts.append(f"  - {club.name} ({club.sport_type})")
            club_parts.append(f"    Location: {club.city}, {club.state}, {club.country}")
            club_parts.append(f"    Members: {club.member_count}")

        return {"content": [{"type": "text", "text": "\n".join(club_parts)}]}

    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"API Error: {str(e)}"}],
            "isError": True,
        }


TOOL = {
    "name": "list-athlete-clubs",
    "description": "Lists the clubs the authenticated athlete belongs to.",
    "inputSchema": {},
    "execute": list_athlete_clubs,
}
