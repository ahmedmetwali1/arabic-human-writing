#!/usr/bin/env python3
"""Check Arabic text: no commas, and fathatan placed on the final letter.

Usage: check_style.py FILE|- [--fix]
--fix rewrites only the fathatan position and prints the text to stdout.
Commas are reported, never removed: the sentence has to be rewritten.
Exit code: 0 clean, 1 problems found.
"""
import re
import sys

# Verbatim material that must stay untouched
PROTECTED = re.compile(r"(«[^«»]*»|﴿[^﴿﴾]*﴾|```.*?```|`[^`\n]*`|https?://\S+)", re.S)
COMMAS = {"\u060c": "فاصلة عربية", ",": "فاصلة", "\u061b": "فاصلة منقوطة",
          ";": "فاصلة منقوطة", "\u066c": "فاصل آلاف", "\uff0c": "فاصلة"}
MISPLACED = re.compile("\u064b([\u0627\u0649])")
STOCK = ["في عالمنا", "تجدر الإشارة", "من الجدير بالذكر", "علاوة على ذلك",
         "مما لا شك فيه", "ليس مجرد", "يلعب دور"]


def outside(text):
    """Yield (offset, chunk) for the parts that are not protected."""
    pos = 0
    for m in PROTECTED.finditer(text):
        yield pos, text[pos:m.start()]
        pos = m.end()
    yield pos, text[pos:]


def fix(text):
    parts = PROTECTED.split(text)
    for i in range(0, len(parts), 2):
        parts[i] = MISPLACED.sub("\\1\u064b", parts[i])
    return "".join(parts)


def check(text):
    errors, warnings = [], []
    line = lambda i: text.count("\n", 0, i) + 1
    for start, chunk in outside(text):
        for i, ch in enumerate(chunk):
            if ch in COMMAS:
                errors.append(f"سطر {line(start + i)}: {COMMAS[ch]}")
        for m in MISPLACED.finditer(chunk):
            errors.append(f"سطر {line(start + m.start())}: التنوين ليس على آخر حرف")
        for phrase in STOCK:
            for m in re.finditer(phrase, chunk):
                warnings.append(f"سطر {line(start + m.start())}: عبارة آلية: {phrase}")
    return errors, warnings


def main(argv):
    args = [a for a in argv if a != "--fix"]
    if len(args) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    if args[0] == "-":
        text = sys.stdin.read()
    else:
        with open(args[0], encoding="utf-8") as f:
            text = f.read()
    if "--fix" in argv:
        text = fix(text)
        sys.stdout.write(text)
    errors, warnings = check(text)
    for msg in errors + warnings:
        print(msg, file=sys.stderr)
    if not errors:
        print("سليم", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
