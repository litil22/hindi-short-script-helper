#!/usr/bin/env python3
"""Estimate voiceover timing and flag script readability heuristics."""
import argparse
import json
import re
from pathlib import Path


def analyse(text, wpm=130):
    """Return metrics without printing or transmitting the script."""
    if wpm <= 0:
        raise ValueError("wpm must be positive")
    words = text.split()
    sentences = [s.strip() for s in re.split(r'[.!?।॥\n]+', text) if s.strip()]
    hook = sentences[0] if sentences else ""
    return {
        "words": len(words),
        "estimated_seconds": round(len(words) * 60 / wpm, 1),
        "sentences": len(sentences),
        "long_sentences": [s for s in sentences if len(s.split()) > 22],
        "hook": hook,
        "hook_words": len(hook.split()),
        "hook_is_long": len(hook.split()) > 14,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="UTF-8 script file")
    parser.add_argument("--wpm", type=int, default=130, help="Speaking pace")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    if args.wpm <= 0:
        parser.error("--wpm must be positive")
    try:
        result = analyse(args.path.read_text(encoding="utf-8-sig"), args.wpm)
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Words: {result['words']}")
        print(f"Estimated voiceover: {result['estimated_seconds']} seconds")
        print(f"Sentences: {result['sentences']}")
        print(f"Long sentences (>22 words): {len(result['long_sentences'])}")
        print(f"Hook ({result['hook_words']} words): {result['hook']}")
        if result["hook_is_long"]:
            print("Consider shortening the hook.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
