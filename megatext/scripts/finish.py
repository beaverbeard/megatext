#!/usr/bin/env python3
"""Apply Russian typography to UTF-8 prose, with an explicit Markdown boundary."""

import argparse
import json
import re
import sys
from pathlib import Path

from milchin import ZoneProtector, proofread


ADDRESS = re.compile(r"(?:[a-z][a-z0-9+.-]*://|www\.|mailto:)[^\s<>\"«»]+"
                     r"|[\w.%+-]+@[\w.-]+\.[a-z]{2,}", re.IGNORECASE)
BLOCK_PREFIX = re.compile(r"^(?:\s|[#>+|:=-]|\d+[.)](?:\s|$))")
INLINE_SYNTAX = re.compile(r"[\\`*_[\]<>|~&$]")
LINE_BREAK = re.compile(r"(\r\n|\n|\r)")


def fix_prose(text, quotes):
    addresses = tuple(match.group() for match in ADDRESS.finditer(text))
    # Protect full spans before the upstream parser masks pieces of nested URLs
    # or inline code inside them.
    protector = ZoneProtector(text)
    masked = protector.mask_quotes(text, (*quotes, *addresses))
    result, _ = proofread(masked)
    return protector.unmask(result)


def plain_markdown_line(line):
    return not (BLOCK_PREFIX.search(line) or INLINE_SYNTAX.search(line)
                or re.fullmatch(r"[. \t]*", line))


def finish(text, protected, markdown, prose_lines):
    missing = sum(quote not in text for quote in set(protected))
    if missing:
        raise ValueError(f"не найдены защищённые цитаты: {missing}")

    if markdown:
        if not prose_lines:
            raise ValueError("для Markdown укажи номера безопасных строк прозы в prose_lines")
        lines = LINE_BREAK.split(text)
        for number in sorted(set(prose_lines)):
            index = 2 * (number - 1)
            if index >= len(lines) or not plain_markdown_line(lines[index]):
                raise ValueError(f"строка {number} не подходит для типографики")
            line = lines[index]
            # В Markdown конечные пробелы могут обозначать жёсткий перенос.
            body = line.rstrip(" \t")
            fixed = fix_prose(body, protected)
            if not plain_markdown_line(fixed):
                raise ValueError(f"после типографики строка {number} похожа на разметку")
            lines[index] = fixed + line[len(body):]
        result = "".join(lines)
    else:
        if prose_lines:
            raise ValueError("prose_lines используется только с --markdown")
        result = fix_prose(text, protected)

    if any(result.count(quote) != text.count(quote) for quote in protected):
        raise ValueError("изменились защищённые цитаты")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="исходник в UTF-8")
    parser.add_argument("--markdown", action="store_true", help="сохранить разметку")
    parser.add_argument("--config", type=Path, help="JSON с protected_quotes и prose_lines")
    args = parser.parse_args()
    try:
        config = json.loads(args.config.read_text(encoding="utf-8")) if args.config else {}
        if not isinstance(config, dict) or config.keys() - {"protected_quotes", "prose_lines"}:
            raise ValueError("ожидается объект JSON с protected_quotes и/или prose_lines")
        protected = config.get("protected_quotes", [])
        prose_lines = config.get("prose_lines", [])
        if not isinstance(protected, list) or not all(isinstance(q, str) and q for q in protected):
            raise ValueError("protected_quotes — список непустых строк")
        if not isinstance(prose_lines, list) or not all(type(line) is int and line > 0 for line in prose_lines):
            raise ValueError("prose_lines — список положительных номеров строк")
        markdown = args.markdown or args.input.suffix.lower() in {".md", ".markdown"}
        text = args.input.read_bytes().decode("utf-8")
        result = finish(text, protected, markdown, prose_lines)
        output = result.encode("utf-8")
    except (OSError, ValueError) as error:
        parser.error(str(error))
    sys.stdout.buffer.write(output)


if __name__ == "__main__":
    main()
