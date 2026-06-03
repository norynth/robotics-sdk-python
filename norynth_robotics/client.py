import httpx
from typing import Optional
from norynth_robotics.models import Fleet, Robot, Telemetry, Command


class Client:
    """Norynth Robotics API client."""

    BASE_URL = "https://api.robotics.norynth.com/v1"

    def __init__(self, api_key: str, base_url: Optional[str] = None):
        self.api_key = api_key
        self.base_url = base_url or self.BASE_URL
        self._http = httpx.Client(
            base_url=self.base_url,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
                "User-Agent": "norynth-robotics-python/0.1.0",
            },
        )

    @property
    def fleet(self) -> "FleetResource":
        return FleetResource(self._http)

    @property
    def telemetry(self) -> "TelemetryResource":
        return TelemetryResource(self._http)

    @property
    def robot(self) -> "RobotResource":
        return RobotResource(self._http)

    def close(self):
        self._http.close()


class FleetResource:
    def __init__(self, http: httpx.Client):
        self._http = http

    def list(self) -> list[Robot]:
        resp = self._http.get("/fleet")
        resp.raise_for_status()
        return [Robot(**r) for r in resp.json()["data"]]

    def get(self, robot_id: str) -> Robot:
        resp = self._http.get(f"/fleet/{robot_id}")
        resp.raise_for_status()
        return Robot(**resp.json()["data"])


class TelemetryResource:
    def __init__(self, http: httpx.Client):
        self._http = http

    def get(self, robot_id: str) -> "Telemetry":
        resp = self._http.get(f"/telemetry/{robot_id}")
        resp.raise_for_status()
        return Telemetry(**resp.json()["data"])

    def stream(self, robot_id: str):
        """Stream telemetry via Server-Sent Events."""
        with self._http.stream("GET", f"/telemetry/{robot_id}/stream") as resp:
            for line in resp.iter_lines():
                if line.startswith("data: "):
                    yield Telemetry.model_validate_json(line[6:])


class RobotResource:
    def __init__(self, http: httpx.Client):
        self._http = http

    def command(self, robot_id: str, command: str, **params) -> dict:
        payload = {"command": command, **params}
        resp = self._http.post(f"/robots/{robot_id}/command", json=payload)
        resp.raise_for_status()
        return resp.json()
