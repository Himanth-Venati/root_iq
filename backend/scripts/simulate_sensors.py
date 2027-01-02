"""Send simulated three-pot moisture readings to a running RootIQ API."""
from __future__ import annotations

import argparse
import random
import time
from datetime import datetime, timezone

import httpx

PLANT_NAMES = ("Basil", "Mint", "Tomato")
BASELINE_ADC = (1850.0, 2100.0, 1650.0)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--api", default="http://127.0.0.1:8000", help="RootIQ API base URL")
    parser.add_argument("--interval", type=float, default=5.0, help="Seconds between samples")
    parser.add_argument("--once", action="store_true", help="Send one sample and exit")
    args = parser.parse_args()

    if args.interval <= 0:
        parser.error("--interval must be greater than zero")

    with httpx.Client(base_url=args.api, timeout=10.0) as client:
        plants = client.get("/api/v1/plants")
        plants.raise_for_status()
        existing = {plant["name"]: plant for plant in plants.json()}

        for name in PLANT_NAMES:
            if name not in existing:
                response = client.post(
                    "/api/v1/plants",
                    json={"name": name, "location": "Simulated greenhouse"},
                )
                response.raise_for_status()
                existing[name] = response.json()

        while True:
            observed_at = datetime.now(timezone.utc).isoformat()
            for index, name in enumerate(PLANT_NAMES):
                # Raw ADC counts are intentionally used until physical probes are calibrated.
                value = BASELINE_ADC[index] + random.uniform(-45.0, 45.0)
                response = client.post(
                    "/api/v1/telemetry",
                    json={
                        "plant_id": existing[name]["id"],
                        "sensor_id": f"sim-moisture-pot-{index + 1}",
                        "measurement_type": "soil_moisture_raw",
                        "value": round(value, 1),
                        "unit": "adc_count",
                        "quality": "simulated",
                        "observed_at": observed_at,
                    },
                )
                response.raise_for_status()
                print(f"{name}: {value:.1f} adc_count")

            if args.once:
                break
            time.sleep(args.interval)


if __name__ == "__main__":
    main()
