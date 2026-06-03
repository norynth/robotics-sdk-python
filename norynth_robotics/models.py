from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime


@dataclass
class Telemetry:
    robot_id: str
    battery: float
    signal: float
    altitude: float
    speed: float
    temperature: float
    position: dict
    timestamp: datetime
    status: str


@dataclass
class Robot:
    id: str
    name: str
    model: str
    status: str
    battery: float
    position: dict
    last_seen: datetime
    telemetry: Optional[Telemetry] = None


@dataclass
class Fleet:
    robots: list[Robot] = field(default_factory=list)
    total: int = 0
    online: int = 0
    charging: int = 0
    mission: int = 0


@dataclass
class Command:
    id: str
    robot_id: str
    command: str
    status: str
    created_at: datetime
    completed_at: Optional[datetime] = None
