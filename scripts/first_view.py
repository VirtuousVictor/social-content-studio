#!/usr/bin/env python3
"""Make an anonymous text-only viewing sheet from literal screen and audio cues."""
from __future__ import annotations
import argparse
from decimal import Decimal
import json
from pathlib import Path
import sys


def exact_keys(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError("duplicate field")
        out[key] = value
    return out


def prepare(raw, muted=False):
    data = json.loads(raw, parse_int=Decimal, parse_float=Decimal,
                      object_pairs_hook=exact_keys)
    if not isinstance(data, list) or not data:
        raise ValueError("provide a nonempty array of timed cues")
    sheet = []
    end = Decimal(0)
    for index, row in enumerate(data, 1):
        lead = f"cue {index}"
        if not isinstance(row, dict) or not {"start", "end", "picture"} <= row.keys():
            raise ValueError(lead + " needs start, end and picture")
        if row.keys() - {"start", "end", "picture", "text", "audio"}:
            raise ValueError(lead + " contains unrecognised fields")
        start, stop = row["start"], row["end"]
        if not all(isinstance(n, Decimal) and n.is_finite() for n in (start, stop)):
            raise ValueError(lead + " needs finite numeric seconds")
        if start != end or stop <= start:
            raise ValueError(lead + " must continue the timeline from zero in order")
        end = stop
        for key in ("picture", "text", "audio"):
            if not isinstance(row.get(key, ""), str):
                raise ValueError(lead + " needs string cues")
        if not row["picture"].strip():
            raise ValueError(lead + " needs a visible description")
        visible = {"seconds": f"{start}–{stop}", "picture": row["picture"]}
        if row.get("text", "").strip():
            visible["text"] = row["text"]
        if not muted and row.get("audio", "").strip():
            visible["audio"] = row["audio"]
        sheet.append(visible)
    return sheet


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cues", type=Path, help="UTF-8 JSON array in continuous seconds")
    parser.add_argument("--mute", action="store_true", help="keep actual screen text and omit sound")
    args = parser.parse_args()
    try:
        sheet = prepare(args.cues.read_text(encoding="utf-8-sig"), args.mute)
    except (ValueError, OSError, ArithmeticError) as exc:
        parser.exit(2, "Viewing sheet unavailable. " + str(exc) + "\n")
    print(json.dumps(sheet, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
