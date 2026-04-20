import os
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv


def main():
    env_path = Path(__file__).parent.parent / ".env"
    load_dotenv(env_path)

    client_id = os.getenv("STRAVA_CLIENT_ID")
    client_secret = os.getenv("STRAVA_CLIENT_SECRET")
    code = os.getenv("STRAVA_AUTH_CODE")

    if not client_id or not client_secret:
        print("Error: STRAVA_CLIENT_ID and STRAVA_CLIENT_SECRET must be set in .env")
        sys.exit(1)

    if not code:
        print("Error: STRAVA_AUTH_CODE must be set in .env")
        print("\nTo get the auth code:")
        print("1. Go to https://www.strava.com/oauth/authorize")
        print("2. Use client_id:", client_id)
        print("3. Set redirect_uri to http://localhost")
        print("4. Copy the 'code' parameter from the redirect URL")
        print("5. Add it to your .env file as STRAVA_AUTH_CODE")
        sys.exit(1)

    response = requests.post(
        "https://www.strava.com/oauth/token",
        data={
            "client_id": client_id,
            "client_secret": client_secret,
            "code": code,
            "grant_type": "authorization_code",
        },
    )

    if response.status_code != 200:
        print(f"Error: Failed to exchange code for token: {response.text}")
        sys.exit(1)

    data = response.json()
    access_token = data.get("access_token")
    refresh_token = data.get("refresh_token")
    expires_at = data.get("expires_at")

    if not access_token or not refresh_token:
        print("Error: Response missing access_token or refresh_token")
        sys.exit(1)

    # Save tokens to .env
    lines = []
    if env_path.exists():
        with open(env_path) as f:
            lines = f.readlines()

    new_lines = []
    access_updated = False
    refresh_updated = False

    for line in lines:
        if line.startswith("STRAVA_ACCESS_TOKEN="):
            new_lines.append(f"STRAVA_ACCESS_TOKEN={access_token}\n")
            access_updated = True
        elif line.startswith("STRAVA_REFRESH_TOKEN="):
            new_lines.append(f"STRAVA_REFRESH_TOKEN={refresh_token}\n")
            refresh_updated = True
        else:
            new_lines.append(line)

    if not access_updated:
        new_lines.append(f"STRAVA_ACCESS_TOKEN={access_token}\n")
    if not refresh_updated:
        new_lines.append(f"STRAVA_REFRESH_TOKEN={refresh_token}\n")

    with open(env_path, "w") as f:
        f.writelines(new_lines)

    print(f"Successfully authenticated!")
    print(f"Access token expires at: {expires_at}")


if __name__ == "__main__":
    main()
