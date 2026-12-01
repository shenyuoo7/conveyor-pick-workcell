"""Replay sensor and wrapper outcomes for a Niryo conveyor demonstration."""
import argparse
import json
from pathlib import Path


EVENTS = {
    "present", "clear", "vision_found", "vision_missing",
    "place_verified", "place_failed", "timeout", "reset",
}


def replay(events, vision_retries=1):
    if type(vision_retries) is not int or vision_retries < 0:
        raise ValueError("vision_retries must be a nonnegative integer")
    state, count, failures = "feeding", 0, 0
    actions = []
    cleared = False
    for event in events:
        if event not in EVENTS:
            raise ValueError(f"unknown event {event!r}")
        if state == "fault":
            if event in {"clear", "present"}:
                cleared = event == "clear"
            elif event == "reset" and cleared:
                state = "feeding"
                actions.append("start_conveyor")
            continue
        if event == "timeout":
            if state == "feeding":
                actions.append("stop_conveyor")
            state = "fault"
            cleared = False
        elif state == "feeding" and event == "present":
            state, failures = "vision", 0
            actions.extend(["stop_conveyor", "request_vision"])
        elif state == "vision" and event == "vision_found":
            state = "placing"
            actions.append("request_place")
        elif state == "vision" and event == "vision_missing":
            failures += 1
            if failures > vision_retries:
                state = "fault"
                cleared = False
            else:
                actions.append("request_vision")
        elif state == "placing" and event == "place_verified":
            count += 1
            state = "awaiting_clear"
        elif state == "placing" and event == "place_failed":
            state = "fault"
            cleared = False
        elif state == "awaiting_clear" and event == "clear":
            state = "feeding"
            actions.append("start_conveyor")
    return {"state": state, "count": count, "actions": actions}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("events", type=Path, help="JSON array of recorded events")
    parser.add_argument("--vision-retries", type=int, default=1)
    args = parser.parse_args()
    result = replay(json.loads(args.events.read_text(encoding="utf-8")), args.vision_retries)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
