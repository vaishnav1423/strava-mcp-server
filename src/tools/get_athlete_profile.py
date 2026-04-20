import os

from strava_client import client


def get_athlete_profile() -> dict:
    """Fetches the profile information for the authenticated athlete."""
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
        athlete = client.get_authenticated_athlete(token)

        profile_parts = [
            f"Profile for {athlete.firstname} {athlete.lastname} (ID: {athlete.id})",
            f"   - Username: {athlete.username or 'N/A'}",
            f"   - Location: {', '.join(filter(None, [athlete.city, athlete.state, athlete.country])) or 'N/A'}",
            f"   - Sex: {athlete.sex or 'N/A'}",
            f"   - Weight: {f'{athlete.weight} kg' if athlete.weight else 'N/A'}",
            f"   - Measurement Units: {athlete.measurement_preference}",
            f"   - Strava Summit Member: {'Yes' if athlete.summit else 'No'}",
            f"   - Profile Image (Medium): {athlete.profile_medium}",
            f"   - Joined Strava: {athlete.created_at.strftime('%Y-%m-%d') if athlete.created_at else 'N/A'}",
            f"   - Last Updated: {athlete.updated_at.strftime('%Y-%m-%d') if athlete.updated_at else 'N/A'}",
        ]

        return {"content": [{"type": "text", "text": "\n".join(profile_parts)}]}

    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"API Error: {str(e)}"}],
            "isError": True,
        }


TOOL = {
    "name": "get-athlete-profile",
    "description": "Fetches the profile information for the authenticated athlete, including their unique numeric ID needed for other tools like get-athlete-stats.",
    "inputSchema": {},
    "execute": get_athlete_profile,
}
