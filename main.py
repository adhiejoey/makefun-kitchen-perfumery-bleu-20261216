#!/usr/bin/env python3
"""Kitchen perfumery, inspired-by Bleu — 30 g formula.

Writes entry.txt into $MAKEFUN_OUTPUT_DIR (stdlib only).
"""
import os

ENTRY = "Inspired-by Bleu, from public notes only. Makes 30 g. Fragrance oils, 6.0 g: grapefruit 1.2 g, lemon 0.9 g, mint 0.3 g, ginger 0.6 g, cedarwood 1.5 g, sandalwood 1.0 g, incense 0.5 g. Perfumer's alcohol 24.0 g. Weigh the woods and incense into a clean glass bottle first, add ginger, then the citrus and mint last so the bright notes stay bright. Swirl 30 seconds, add alcohol, cap tightly. Macerate 14 days in a dark cupboard, swirling once a day; the cedar-incense base deepens in week two while the citrus softens. Rest 2 days, decant into a spray bottle, label with the date. Safety: patch-test one drop on the inner elbow, wait 24 hours, and stop if it itches or reddens."


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    return "/output" if os.path.isdir("/output") else "output"


def write_entry(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    return path


def main():
    write_entry(output_dir())
    print(ENTRY)


if __name__ == "__main__":
    main()
