#!/usr/bin/env python3
"""Convert a Markdown checklist to a structured task-list payload.

The helper prints JSON for the calling agent to publish through the
compatible task-list publishing tool when the current host exposes one. It does not contact a server.
"""
import argparse
import json
from pathlib import Path
from workflow_log import emit
from checklist_parser import parse_checklist


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--record", type=Path, help="Development record containing checklist.md and record.json")
    source.add_argument("--checklist", type=Path, help="Any skill Markdown checklist")
    parser.add_argument("--id", help="Stable checklist ID (defaults to record directory name)")
    parser.add_argument("--title")
    parser.add_argument("--mode", choices=["merge", "replace"], default="merge")
    parser.add_argument("--output", type=Path, help="Write JSON here instead of stdout")
    args = parser.parse_args()
    try:
        metadata = json.loads((args.record / "record.json").read_text()) if args.record else {}
        checklist = args.record / "checklist.md" if args.record else args.checklist
        identifier = args.id or (args.record.name if args.record else None)
        if not identifier:
            raise ValueError("--id is required with --checklist")
        payload = {
            "id": identifier,
            "title": args.title or metadata.get("title") or checklist.stem,
            "mode": args.mode,
            "items": parse_checklist(checklist.read_text()),
        }
        emit("checklist.convert", record=str(args.record) if args.record else None, itemCount=len(payload["items"]), outcome="success", published=False)
        result = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
        if args.output:
            args.output.write_text(result)
        else:
            print(result, end="")
    except (OSError, ValueError) as error:
        emit("checklist.convert", outcome="failed", errorType=type(error).__name__, published=False)
        parser.exit(1, str(error) + "\n")


if __name__ == "__main__":
    main()
