from pathlib import Path
import json


def load_responses(*directories):
    buckets = {
        "yes": [],
        "unclear": [],
        "no": [],
    }

    for directory in directories:
        path = Path(directory)
        if not path.exists():
            continue

        for file in path.glob("*.json"):
            with open(file, encoding="utf-8") as f:
                pack = json.load(f)

            for response in pack["responses"]:
                buckets[response["category"]].append(response)

    return buckets
