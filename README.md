[![PyPI](https://img.shields.io/badge/PyPI-norynth--robotics-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/norynth-robotics/)
[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-Apache%202.0-red?style=flat-square)](LICENSE)
[![Docs](https://img.shields.io/badge/Docs-robotics.norynth.com-00C853?style=flat-square)](https://robotics.norynth.com/docs)

# Norynth Robotics — Python SDK

> Python client library for the Norynth Robotics platform.
> Fleet management, telemetry, and robot control.

## Installation

```bash
pip install norynth-robotics
```

## Quick Start

```python
from norynth_robotics import Client

# Initialize with your API key
client = Client(api_key="nr_live_xxxxxxxxxxxx")

# List all robots in your fleet
fleet = client.fleet.list()
for robot in fleet:
    print(f"{robot.name}: {robot.status}")

# Get telemetry for a specific robot
telemetry = client.telemetry.get(robot_id="T-8000-01")
print(f"Battery: {telemetry.battery}%")
print(f"Position: {telemetry.position}")

# Send a command
client.robot.command(robot_id="SKYHAWK-07", command="MISSION_START")
```

## Documentation

Full API reference: [robotics.norynth.com/docs/fleet-api](https://robotics.norynth.com/docs/fleet-api)

## Development

```bash
git clone https://github.com/norynth/robotics-sdk-python.git
cd robotics-sdk-python
pip install -e ".[dev]"
pytest
```

## License

Apache 2.0
