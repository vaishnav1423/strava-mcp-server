import os
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

import pydantic
import requests


class BaseAthlete(pydantic.BaseModel):
    id: int
    resource_state: int


class DetailedAthlete(BaseAthlete):
    username: Optional[str] = None
    firstname: str
    lastname: str
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    sex: Optional[str] = None
    premium: bool = False
    summit: bool = False
    created_at: datetime
    updated_at: datetime
    profile_medium: str
    profile: str
    weight: Optional[float] = None
    measurement_preference: Optional[str] = None


class ActivityTotal(pydantic.BaseModel):
    count: int
    distance: float
    moving_time: int
    elapsed_time: int
    elevation_gain: float
    achievement_count: Optional[int] = None


class ActivityStats(pydantic.BaseModel):
    biggest_ride_distance: Optional[float] = None
    biggest_climb_elevation_gain: Optional[float] = None
    recent_ride_totals: ActivityTotal
    recent_run_totals: ActivityTotal
    recent_swim_totals: ActivityTotal
    ytd_ride_totals: ActivityTotal
    ytd_run_totals: ActivityTotal
    ytd_swim_totals: ActivityTotal
    all_ride_totals: ActivityTotal
    all_run_totals: ActivityTotal
    all_swim_totals: ActivityTotal


class SummaryGear(pydantic.BaseModel):
    id: str
    resource_state: int
    primary: bool
    name: str
    distance: float


class Map(pydantic.BaseModel):
    id: str
    summary_polyline: Optional[str] = None
    resource_state: int


class SummarySegment(pydantic.BaseModel):
    id: int
    name: str
    activity_type: str
    distance: float
    average_grade: float
    maximum_grade: float
    elevation_high: Optional[float] = None
    elevation_low: Optional[float] = None
    start_latlng: Optional[list[float]] = None
    end_latlng: Optional[list[float]] = None
    climb_category: Optional[int] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    private: Optional[bool] = False
    starred: Optional[bool] = False


class DetailedSegment(SummarySegment):
    created_at: datetime
    updated_at: datetime
    total_elevation_gain: Optional[float] = None
    map: Optional[Map] = None
    effort_count: int
    athlete_count: int
    hazardous: bool
    star_count: int


class ExplorerSegment(pydantic.BaseModel):
    id: int
    name: str
    climb_category: int
    climb_category_desc: str
    avg_grade: float
    start_latlng: list[float]
    end_latlng: list[float]
    elev_difference: float
    distance: float
    points: str
    starred: Optional[bool] = False


class ExplorerResponse(pydantic.BaseModel):
    segments: list[ExplorerSegment]


class MetaActivity(pydantic.BaseModel):
    id: int


class DetailedActivity(pydantic.BaseModel):
    id: int
    resource_state: int
    athlete: BaseAthlete
    name: str
    distance: Optional[float] = None
    moving_time: Optional[int] = None
    elapsed_time: int
    total_elevation_gain: Optional[float] = None
    type: str
    sport_type: str
    start_date: datetime
    start_date_local: datetime
    timezone: str
    start_latlng: Optional[list[float]] = None
    end_latlng: Optional[list[float]] = None
    achievement_count: Optional[int] = None
    kudos_count: int
    comment_count: int
    athlete_count: Optional[int] = None
    photo_count: int
    map: Optional[Map] = None
    trainer: bool = False
    commute: bool = False
    manual: bool = False
    private: bool = False
    flagged: bool = False
    gear_id: Optional[str] = None
    average_speed: Optional[float] = None
    max_speed: Optional[float] = None
    average_cadence: Optional[float] = None
    average_temp: Optional[int] = None
    average_watts: Optional[float] = None
    max_watts: Optional[int] = None
    weighted_average_watts: Optional[int] = None
    kilojoules: Optional[float] = None
    device_watts: Optional[bool] = None
    has_heartrate: bool = False
    average_heartrate: Optional[float] = None
    max_heartrate: Optional[float] = None
    calories: Optional[float] = None
    description: Optional[str] = None
    gear: Optional[SummaryGear] = None
    device_name: Optional[str] = None


class DetailedSegmentEffort(pydantic.BaseModel):
    id: int
    activity: MetaActivity
    athlete: BaseAthlete
    segment: SummarySegment
    name: str
    elapsed_time: int
    moving_time: int
    start_date: datetime
    start_date_local: datetime
    distance: float
    start_index: Optional[int] = None
    end_index: Optional[int] = None
    average_cadence: Optional[float] = None
    device_watts: Optional[bool] = None
    average_watts: Optional[float] = None
    average_heartrate: Optional[float] = None
    max_heartrate: Optional[float] = None
    kom_rank: Optional[int] = None
    pr_rank: Optional[int] = None
    hidden: Optional[bool] = None


class Route(pydantic.BaseModel):
    athlete: BaseAthlete
    description: Optional[str] = None
    distance: float
    elevation_gain: Optional[float] = None
    id: int
    id_str: str
    map: Optional[Map] = None
    name: str
    private: bool
    resource_state: int
    starred: bool
    sub_type: int
    type: int
    created_at: datetime
    updated_at: datetime
    estimated_moving_time: Optional[int] = None


class SummaryClub(pydantic.BaseModel):
    id: int
    resource_state: int
    name: str
    profile_medium: str
    cover_photo: Optional[str] = None
    cover_photo_small: Optional[str] = None
    sport_type: str
    activity_types: list[str]
    city: str
    state: str
    country: str
    private: bool
    member_count: int
    featured: bool
    verified: bool
    url: Optional[str] = None


class Lap(pydantic.BaseModel):
    id: int
    resource_state: int
    name: str
    activity: BaseAthlete
    athlete: BaseAthlete
    elapsed_time: int
    moving_time: int
    start_date: datetime
    start_date_local: datetime
    distance: float
    start_index: Optional[int] = None
    end_index: Optional[int] = None
    total_elevation_gain: Optional[float] = None
    average_speed: Optional[float] = None
    max_speed: Optional[float] = None
    average_cadence: Optional[float] = None
    average_watts: Optional[float] = None
    device_watts: Optional[bool] = None
    average_heartrate: Optional[float] = None
    max_heartrate: Optional[float] = None
    lap_index: int
    split: Optional[int] = None


class DistributionBucket(pydantic.BaseModel):
    max: float
    min: float
    time: int


class Zone(pydantic.BaseModel):
    min: float
    max: Optional[float] = None


class HeartRateZone(pydantic.BaseModel):
    custom_zones: bool
    zones: list[Zone]
    distribution_buckets: Optional[list[DistributionBucket]] = None
    resource_state: Optional[int] = None
    sensor_based: Optional[bool] = None
    points: Optional[int] = None
    type: Optional[str] = None


class PowerZone(pydantic.BaseModel):
    zones: list[Zone]
    distribution_buckets: Optional[list[DistributionBucket]] = None
    resource_state: Optional[int] = None


class StrainZone(pydantic.BaseModel):
    zones: list[Zone]
    resource_state: Optional[int] = None


class Zones(pydantic.BaseModel):
    heart_rate: HeartRateZone
    power: PowerZone
    pace: Optional[Zone] = None
    cadence: Optional[Zone] = None
    elevation: Optional[Zone] = None
    strain: Optional[StrainZone] = None


class StreamSet(pydantic.BaseModel):
    stream_set: bool
    sensor_keys: list[str]


# --- API Client ---


class StravaClient:
    def __init__(self):
        self.base_url = "https://www.strava.com/api/v3"
        self.session = requests.Session()

    def _get_env_path(self) -> Path:
        return Path(__file__).parent.parent / ".env"

    def _update_tokens_in_env_file(self, access_token: str, refresh_token: str) -> None:
        env_path = self._get_env_path()
        if not env_path.exists():
            return

        lines = []
        new_lines = []
        access_updated = False
        refresh_updated = False

        try:
            with open(env_path) as f:
                lines = f.readlines()
        except Exception:
            return

        for line in lines:
            if line.startswith("STRAVA_ACCESS_TOKEN="):
                new_lines.append(f"STRAVA_ACCESS_TOKEN={access_token}\n")
                access_updated = True
            elif line.startswith("STRAVA_REFRESH_TOKEN="):
                new_lines.append(f"STRAVA_REFRESH_TOKEN={refresh_token}\n")
                refresh_updated = True
            elif line.strip():
                new_lines.append(line)

        if not access_updated:
            new_lines.append(f"STRAVA_ACCESS_TOKEN={access_token}\n")
        if not refresh_updated:
            new_lines.append(f"STRAVA_REFRESH_TOKEN={refresh_token}\n")

        try:
            with open(env_path, "w") as f:
                f.writelines(new_lines)
        except Exception:
            pass

    def _refresh_access_token(self) -> str:
        refresh_token = os.getenv("STRAVA_REFRESH_TOKEN")
        client_id = os.getenv("STRAVA_CLIENT_ID")
        client_secret = os.getenv("STRAVA_CLIENT_SECRET")

        if not refresh_token or not client_id or not client_secret:
            raise ValueError("Missing refresh credentials in .env")

        response = requests.post(
            "https://www.strava.com/oauth/token",
            data={
                "client_id": client_id,
                "client_secret": client_secret,
                "refresh_token": refresh_token,
                "grant_type": "refresh_token",
            },
        )
        response.raise_for_status()
        data = response.json()

        new_access_token = data.get("access_token")
        new_refresh_token = data.get("refresh_token")

        if not new_access_token or not new_refresh_token:
            raise Exception("Refresh response missing required tokens")

        os.environ["STRAVA_ACCESS_TOKEN"] = new_access_token
        os.environ["STRAVA_REFRESH_TOKEN"] = new_refresh_token
        self._update_tokens_in_env_file(new_access_token, new_refresh_token)
        return new_access_token

    def _handle_api_error(
        self, error: Exception, context: str, retry_fn: Optional[callable] = None
    ) -> Any:
        if isinstance(error, requests.exceptions.HTTPError) and error.response is not None:
            if error.response.status_code == 401 and retry_fn:
                try:
                    new_token = self._refresh_access_token()
                    return retry_fn()
                except Exception:
                    pass

            if error.response.status_code == 402:
                raise Exception(
                    f"SUBSCRIPTION_REQUIRED: Access to this feature requires a Strava subscription. Context: {context}"
                )

        raise Exception(f"Strava API Error in {context}: {error}")

    def get_recent_activities(self, access_token: str, per_page: int = 30) -> list[dict]:
        if not access_token:
            raise ValueError("Strava access token is required.")

        try:
            response = self.session.get(
                f"{self.base_url}/athlete/activities",
                headers={"Authorization": f"Bearer {access_token}"},
                params={"per_page": per_page},
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            if e.response and e.response.status_code == 401:
                return self.get_recent_activities(
                    os.environ.get("STRAVA_ACCESS_TOKEN", ""), per_page
                )
            raise

    def get_all_activities(
        self,
        access_token: str,
        page: int = 1,
        per_page: int = 200,
        before: Optional[int] = None,
        after: Optional[int] = None,
    ) -> list[dict]:
        if not access_token:
            raise ValueError("Strava access token is required.")

        all_activities = []
        current_page = page
        has_more = True

        while has_more:
            params = {"page": current_page, "per_page": per_page}
            if before is not None:
                params["before"] = before
            if after is not None:
                params["after"] = after

            response = self.session.get(
                f"{self.base_url}/athlete/activities",
                headers={"Authorization": f"Bearer {access_token}"},
                params=params,
            )
            response.raise_for_status()
            activities = response.json()
            all_activities.extend(activities)
            has_more = len(activities) == per_page
            current_page += 1

        return all_activities

    def get_authenticated_athlete(self, access_token: str) -> DetailedAthlete:
        if not access_token:
            raise ValueError("Strava access token is required.")

        try:
            response = self.session.get(
                f"{self.base_url}/athlete",
                headers={"Authorization": f"Bearer {access_token}"},
            )
            response.raise_for_status()
            data = response.json()
            return DetailedAthlete.model_validate(data)
        except requests.exceptions.HTTPError as e:
            if e.response and e.response.status_code == 401:
                return self.get_authenticated_athlete(os.environ.get("STRAVA_ACCESS_TOKEN", ""))
            raise

    def get_athlete_stats(self, access_token: str, athlete_id: int) -> ActivityStats:
        if not access_token:
            raise ValueError("Strava access token is required.")
        if not athlete_id:
            raise ValueError("Athlete ID is required to fetch stats.")

        try:
            response = self.session.get(
                f"{self.base_url}/athletes/{athlete_id}/stats",
                headers={"Authorization": f"Bearer {access_token}"},
            )
            response.raise_for_status()
            data = response.json()
            return ActivityStats.model_validate(data)
        except requests.exceptions.HTTPError as e:
            if e.response and e.response.status_code == 401:
                return self.get_athlete_stats(os.environ.get("STRAVA_ACCESS_TOKEN", ""), athlete_id)
            raise

    def get_activity_by_id(self, access_token: str, activity_id: int) -> DetailedActivity:
        if not access_token:
            raise ValueError("Strava access token is required.")
        if not activity_id:
            raise ValueError("Activity ID is required to fetch details.")

        try:
            response = self.session.get(
                f"{self.base_url}/activities/{activity_id}",
                headers={"Authorization": f"Bearer {access_token}"},
            )
            response.raise_for_status()
            data = response.json()
            return DetailedActivity.model_validate(data)
        except requests.exceptions.HTTPError as e:
            if e.response and e.response.status_code == 401:
                return self.get_activity_by_id(
                    os.environ.get("STRAVA_ACCESS_TOKEN", ""), activity_id
                )
            raise

    def list_athlete_clubs(self, access_token: str) -> list[SummaryClub]:
        if not access_token:
            raise ValueError("Strava access token is required.")

        try:
            response = self.session.get(
                f"{self.base_url}/athlete/clubs",
                headers={"Authorization": f"Bearer {access_token}"},
            )
            response.raise_for_status()
            data = response.json()
            return [SummaryClub.model_validate(item) for item in data]
        except requests.exceptions.HTTPError as e:
            if e.response and e.response.status_code == 401:
                return self.list_athlete_clubs(os.environ.get("STRAVA_ACCESS_TOKEN", ""))
            raise

    def list_starred_segments(self, access_token: str) -> list[SummarySegment]:
        if not access_token:
            raise ValueError("Strava access token is required.")

        try:
            response = self.session.get(
                f"{self.base_url}/segments/starred",
                headers={"Authorization": f"Bearer {access_token}"},
            )
            response.raise_for_status()
            data = response.json()
            return [SummarySegment.model_validate(item) for item in data]
        except requests.exceptions.HTTPError as e:
            if e.response and e.response.status_code == 401:
                return self.list_starred_segments(os.environ.get("STRAVA_ACCESS_TOKEN", ""))
            raise

    def get_segment_by_id(self, access_token: str, segment_id: int) -> DetailedSegment:
        if not access_token:
            raise ValueError("Strava access token is required.")
        if not segment_id:
            raise ValueError("Segment ID is required.")

        try:
            response = self.session.get(
                f"{self.base_url}/segments/{segment_id}",
                headers={"Authorization": f"Bearer {access_token}"},
            )
            response.raise_for_status()
            data = response.json()
            return DetailedSegment.model_validate(data)
        except requests.exceptions.HTTPError as e:
            if e.response and e.response.status_code == 401:
                return self.get_segment_by_id(os.environ.get("STRAVA_ACCESS_TOKEN", ""), segment_id)
            raise

    def explore_segments(
        self,
        access_token: str,
        bounds: str,
        activity_type: Optional[str] = None,
        min_cat: Optional[int] = None,
        max_cat: Optional[int] = None,
    ) -> ExplorerResponse:
        if not access_token:
            raise ValueError("Strava access token is required.")
        if not bounds:
            raise ValueError("Bounds are required for exploring segments.")

        params = {"bounds": bounds}
        if activity_type:
            params["activity_type"] = activity_type
        if min_cat is not None:
            params["min_cat"] = min_cat
        if max_cat is not None:
            params["max_cat"] = max_cat

        try:
            response = self.session.get(
                f"{self.base_url}/segments/explore",
                headers={"Authorization": f"Bearer {access_token}"},
                params=params,
            )
            response.raise_for_status()
            data = response.json()
            return ExplorerResponse.model_validate(data)
        except requests.exceptions.HTTPError as e:
            if e.response and e.response.status_code == 401:
                return self.explore_segments(
                    os.environ.get("STRAVA_ACCESS_TOKEN", ""), bounds, activity_type
                )
            raise

    def star_segment(self, access_token: str, segment_id: int, starred: bool) -> DetailedSegment:
        if not access_token:
            raise ValueError("Strava access token is required.")
        if not segment_id:
            raise ValueError("Segment ID is required to star/unstar.")
        if starred is None:
            raise ValueError("Starred status (true/false) is required.")

        try:
            response = self.session.put(
                f"{self.base_url}/segments/{segment_id}/starred",
                headers={
                    "Authorization": f"Bearer {access_token}",
                    "Content-Type": "application/json",
                },
                json={"starred": starred},
            )
            response.raise_for_status()
            data = response.json()
            return DetailedSegment.model_validate(data)
        except requests.exceptions.HTTPError as e:
            if e.response and e.response.status_code == 401:
                return self.star_segment(
                    os.environ.get("STRAVA_ACCESS_TOKEN", ""), segment_id, starred
                )
            raise

    def get_segment_effort(self, access_token: str, effort_id: int) -> DetailedSegmentEffort:
        if not access_token:
            raise ValueError("Strava access token is required.")
        if not effort_id:
            raise ValueError("Segment Effort ID is required to fetch details.")

        try:
            response = self.session.get(
                f"{self.base_url}/segment_efforts/{effort_id}",
                headers={"Authorization": f"Bearer {access_token}"},
            )
            response.raise_for_status()
            data = response.json()
            return DetailedSegmentEffort.model_validate(data)
        except requests.exceptions.HTTPError as e:
            if e.response and e.response.status_code == 401:
                return self.get_segment_effort(os.environ.get("STRAVA_ACCESS_TOKEN", ""), effort_id)
            raise

    def list_segment_efforts(
        self,
        access_token: str,
        segment_id: int,
        start_date_local: Optional[str] = None,
        end_date_local: Optional[str] = None,
        per_page: Optional[int] = None,
    ) -> list[DetailedSegmentEffort]:
        if not access_token:
            raise ValueError("Strava access token is required.")
        if not segment_id:
            raise ValueError("Segment ID is required to list efforts.")

        params = {"segment_id": segment_id}
        if start_date_local:
            params["start_date_local"] = start_date_local
        if end_date_local:
            params["end_date_local"] = end_date_local
        if per_page:
            params["per_page"] = per_page

        try:
            response = self.session.get(
                f"{self.base_url}/segment_efforts",
                headers={"Authorization": f"Bearer {access_token}"},
                params=params,
            )
            response.raise_for_status()
            data = response.json()
            return [DetailedSegmentEffort.model_validate(item) for item in data]
        except requests.exceptions.HTTPError as e:
            if e.response and e.response.status_code == 401:
                return self.list_segment_efforts(
                    os.environ.get("STRAVA_ACCESS_TOKEN", ""),
                    segment_id,
                    start_date_local,
                    end_date_local,
                )
            raise

    def list_athlete_routes(
        self, access_token: str, page: int = 1, per_page: int = 30
    ) -> list[Route]:
        if not access_token:
            raise ValueError("Strava access token is required.")

        try:
            response = self.session.get(
                f"{self.base_url}/athlete/routes",
                headers={"Authorization": f"Bearer {access_token}"},
                params={"page": page, "per_page": per_page},
            )
            response.raise_for_status()
            data = response.json()
            return [Route.model_validate(item) for item in data]
        except requests.exceptions.HTTPError as e:
            if e.response and e.response.status_code == 401:
                return self.list_athlete_routes(os.environ.get("STRAVA_ACCESS_TOKEN", ""), page)
            raise

    def get_route_by_id(self, access_token: str, route_id: str) -> Route:
        try:
            response = self.session.get(
                f"{self.base_url}/routes/{route_id}",
                headers={"Authorization": f"Bearer {access_token}"},
            )
            response.raise_for_status()
            data = response.json()
            return Route.model_validate(data)
        except requests.exceptions.HTTPError as e:
            if e.response and e.response.status_code == 401:
                return self.get_route_by_id(os.environ.get("STRAVA_ACCESS_TOKEN", ""), route_id)
            raise

    def export_route_gpx(self, access_token: str, route_id: str) -> str:
        try:
            response = self.session.get(
                f"{self.base_url}/routes/{route_id}/export_gpx",
                headers={"Authorization": f"Bearer {access_token}"},
            )
            response.raise_for_status()
            return response.text
        except requests.exceptions.HTTPError as e:
            if e.response and e.response.status_code == 401:
                return self.export_route_gpx(os.environ.get("STRAVA_ACCESS_TOKEN", ""), route_id)
            raise

    def export_route_tcx(self, access_token: str, route_id: str) -> str:
        try:
            response = self.session.get(
                f"{self.base_url}/routes/{route_id}/export_tcx",
                headers={"Authorization": f"Bearer {access_token}"},
            )
            response.raise_for_status()
            return response.text
        except requests.exceptions.HTTPError as e:
            if e.response and e.response.status_code == 401:
                return self.export_route_tcx(os.environ.get("STRAVA_ACCESS_TOKEN", ""), route_id)
            raise

    def get_activity_laps(self, access_token: str, activity_id: int) -> list[Lap]:
        if not access_token:
            raise ValueError("Strava access token is required.")

        try:
            response = self.session.get(
                f"{self.base_url}/activities/{activity_id}/laps",
                headers={"Authorization": f"Bearer {access_token}"},
            )
            response.raise_for_status()
            data = response.json()
            return [Lap.model_validate(item) for item in data]
        except requests.exceptions.HTTPError as e:
            if e.response and e.response.status_code == 401:
                return self.get_activity_laps(
                    os.environ.get("STRAVA_ACCESS_TOKEN", ""), activity_id
                )
            raise

    def get_athlete_zones(self, access_token: str) -> Zones:
        if not access_token:
            raise ValueError("Strava access token is required.")

        try:
            response = self.session.get(
                f"{self.base_url}/athlete/zones",
                headers={"Authorization": f"Bearer {access_token}"},
            )
            response.raise_for_status()
            data = response.json()
            return Zones.model_validate(data)
        except requests.exceptions.HTTPError as e:
            if e.response and e.response.status_code == 401:
                return self.get_athlete_zones(os.environ.get("STRAVA_ACCESS_TOKEN", ""))
            raise


# Default client instance
client = StravaClient()
