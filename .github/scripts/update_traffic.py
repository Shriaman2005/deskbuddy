"""Merge GitHub's daily traffic into the archive and refresh the README clone badge."""

import json
import re
import sys
from datetime import datetime
from pathlib import Path


def update_traffic(views_file, clones_file):
    archive = Path(".github/traffic.json")
    history = json.loads(archive.read_text(encoding="utf-8")) if archive.exists() else {
        "views": {},
        "clones": {},
    }
    readme = Path("README.md")
    text = readme.read_text(encoding="utf-8")

    for metric, response in (("views", views_file), ("clones", clones_file)):
        rows = json.loads(response.read_text(encoding="utf-8"))[metric]
        if not isinstance(rows, list):
            raise ValueError(f"Expected a list of daily {metric}")

        daily = history[metric]
        for row in rows:
            day = datetime.strptime(row["timestamp"], "%Y-%m-%dT00:00:00Z").date().isoformat()
            count = row["count"]
            if type(count) is not int or count < 0:
                raise ValueError(f"Invalid {metric} count for {day}")
            daily[day] = count

        if metric == "views":  # Keep the history without publishing a README badge.
            continue

        badge_url = f"https://img.shields.io/badge/{metric.capitalize()}%20tracked-"
        text, matches = re.subn(
            re.escape(badge_url) + r"(?:pending|[0-9]+)-blue",
            f"{badge_url}{sum(daily.values())}-blue",
            text,
        )
        if matches != 1:
            raise ValueError(f"Expected exactly one README badge for {metric}")

    archive.write_text(json.dumps(history, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    readme.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    update_traffic(Path(sys.argv[1]), Path(sys.argv[2]))
