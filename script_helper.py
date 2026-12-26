#!/usr/bin/env python3
"""Check a Hindi/Hinglish Shorts script: duration, rhythm, hook."""
import sys, re

def analyse(text):
    words = text.split()
    sentences = [s.strip() for s in re.split(r'[.!?।\n]+', text) if s.strip()]
    # Hindi voiceover pace ~130 words/minute
    minutes = len(words) / 130
    print(f"Words: {len(words)}")
    print(f"Estimated voiceover: {minutes*60:.0f} seconds")
    print(f"Sentences: {len(sentences)}")
    long_ones = [s for s in sentences if len(s.split()) > 22]
    if long_ones:
        print(f"Long sentences (>22 words): {len(long_ones)} - break these for rhythm")
    if sentences:
        hook = sentences[0]
        print(f"Hook line ({len(hook.split())} words): {hook}")
        if len(hook.split()) > 14:
            print("Hook is long - keep first line short and emotional")
    print("Reminder: end with a black source frame listing your sources.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 script_helper.py script.txt"); sys.exit(1)
    analyse(open(sys.argv[1], encoding="utf-8").read())
