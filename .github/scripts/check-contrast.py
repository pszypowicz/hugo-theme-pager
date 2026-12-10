#!/usr/bin/env python3
"""
Check that every text color token meets a WCAG contrast ratio.

Reads the palette from a design-token CSS file. The first `:root { ... }`
block is the light palette. The `:root` block inside
`@media (prefers-color-scheme: dark)` is the dark palette, and any token it
does not redefine falls back to the light value.

Each of --ink, --ink-2, --ink-3, --accent and --accent-2 is checked against
--paper and --paper-2 in both modes, using the WCAG 2.x relative-luminance
formula. Text tokens and backgrounds must be written as #RRGGBB.

Exits 1 if any pair is below --min, 2 on a parse error.

Example:
  check-contrast.py --tokens assets/css/_tokens.css --min 4.5
"""

from __future__ import annotations

import argparse
import re
import sys

TEXT_TOKENS = ["--ink", "--ink-2", "--ink-3", "--accent", "--accent-2"]
BACKGROUNDS = ["--paper", "--paper-2"]

HEX_RE = re.compile(r"^#([0-9A-Fa-f]{6})$")
DECL_RE = re.compile(r"(--[\w-]+)\s*:\s*([^;]+);")
COMMENT_RE = re.compile(r"/\*.*?\*/", re.S)


def extract_block(text: str, start: int) -> str:
    """Return the body of the brace block whose `{` is at or after start."""
    open_at = text.index("{", start)
    depth = 0
    for i in range(open_at, len(text)):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[open_at + 1 : i]
    raise ValueError("unbalanced braces in tokens file")


def parse_decls(block: str) -> dict[str, str]:
    return {m.group(1): m.group(2).strip() for m in DECL_RE.finditer(block)}


def parse_palettes(text: str) -> tuple[dict[str, str], dict[str, str]]:
    text = COMMENT_RE.sub("", text)
    root = re.search(r":root\s*\{", text)
    if not root:
        raise ValueError("no :root block found")
    light = parse_decls(extract_block(text, root.start()))

    dark = dict(light)
    media = re.search(r"@media\s*\(\s*prefers-color-scheme\s*:\s*dark\s*\)\s*\{", text)
    if not media:
        raise ValueError("no prefers-color-scheme: dark block found")
    media_body = extract_block(text, media.start())
    inner = re.search(r":root\s*\{", media_body)
    if not inner:
        raise ValueError("no :root inside the dark media block")
    dark.update(parse_decls(extract_block(media_body, inner.start())))
    return light, dark


def to_rgb(mode: str, name: str, value: str | None) -> tuple[int, int, int]:
    if value is None:
        raise ValueError(f"{mode} {name} is not defined")
    m = HEX_RE.match(value)
    if not m:
        raise ValueError(f"{mode} {name} must be #RRGGBB, got {value!r}")
    h = m.group(1)
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def luminance(rgb: tuple[int, int, int]) -> float:
    def channel(c: int) -> float:
        s = c / 255
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = (channel(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check text color tokens against WCAG contrast ratios.",
        epilog="Example: check-contrast.py --tokens assets/css/_tokens.css --min 4.5",
    )
    parser.add_argument("--tokens", required=True, metavar="PATH",
                        help="path to the tokens CSS file")
    parser.add_argument("--min", type=float, default=4.5, metavar="FLOAT",
                        help="minimum contrast ratio (default: 4.5)")
    args = parser.parse_args()

    try:
        with open(args.tokens, encoding="utf-8") as f:
            light, dark = parse_palettes(f.read())
        failures = []
        for mode, palette in (("light", light), ("dark", dark)):
            for bg in BACKGROUNDS:
                bg_rgb = to_rgb(mode, bg, palette.get(bg))
                for token in TEXT_TOKENS:
                    r = ratio(to_rgb(mode, token, palette.get(token)), bg_rgb)
                    line = f"{mode} {token} on {bg} {r:.2f}"
                    print(line)
                    if r < args.min:
                        failures.append(line)
    except (OSError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    if failures:
        print(f"\nFAIL: {len(failures)} pair(s) below {args.min}:")
        for line in failures:
            print(f"  {line}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
