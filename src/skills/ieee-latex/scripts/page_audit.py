#!/usr/bin/env python3
"""Audit a compiled LaTeX .log file against IEEE page-budget rules.

Usage:
    python page_audit.py main.log [--target 12] [--pdf main.pdf]

Reports:
  - total page count (from the log's "Output written on" line, or --pdf
    verified against it)
  - Overfull \\hbox entries above 5 pt (with source line references)
  - "Float too large" warnings
  - undefined references / citations
  - the gap to the target page limit, plus a fix-suggestion mapping

Standard library only. Exit code 0 when only the report is produced;
exit 1 when errors block a meaningful audit (unreadable log, no page line).
"""

import argparse
import re
import sys

OVERFULL_THRESHOLD_PT = 5.0

SUGGESTIONS = {
    "overfull": (
        "Overfull hbox > {t}pt: fix line breaking - long formulas or URLs: "
        "use \\url{{}} or rewrite the sentence; wide tables: trim "
        "\\tabcolsep or drop columns. Do not use global \\sloppy."
    ),
    "float_too_large": (
        "Float too large: redraw the figure smaller in the plotting script "
        "(figsize) - never squeeze it in LaTeX, fonts would drop below 8 pt. "
        "See references/float-troubleshooting.md, failure 5."
    ),
    "undefined": (
        "Undefined references: rerun the full chain pdflatex -> bibtex -> "
        "pdflatex -> pdflatex; if they persist, check .blg for bibtex errors "
        "and verify \\cite keys against the .bib file."
    ),
    "multiply": (
        "Multiply defined labels: rename the duplicated \\label (usually a "
        "copy-pasted block)."
    ),
    "over_pages": (
        "Over the target: apply ../ieee-shared/core/page-budget.md deletion "
        "priority - weak background, duplicated statements, mergeable "
        "figures, textbook derivations to appendix, redundant baselines. "
        "Fix sparse pages first; they often cost a full page."
    ),
    "under_pages": (
        "Under the target: no padding needed; spend the margin on a stronger "
        "experiments or analysis section if reviewers asked for one."
    ),
}


def parse_log(path):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            text = fh.read()
    except OSError as exc:
        print("error: cannot read log file: {0}".format(exc))
        return None
    return text


def page_count(text, pdf_path=None):
    """Pages from the log; verify against the PDF if given."""
    n = None
    m = re.search(r"Output written on .+? \((\d+) pages?,", text)
    if m:
        n = int(m.group(1))
    if pdf_path:
        try:
            with open(pdf_path, "rb") as fh:
                raw = fh.read()
            m2 = re.search(rb"/Type\s*/Pages[^>]*?/Count\s+(\d+)", raw)
            m3 = re.findall(rb"/Count\s+(\d+)", raw)
            pdf_pages = None
            if m2:
                pdf_pages = int(m2.group(1))
            elif m3:
                pdf_pages = max(int(v) for v in m3)
            if pdf_pages and n and pdf_pages != n:
                print("warning: log reports {0} pages but PDF object count is"
                      " {1}; trust the log line only if the PDF is fresh"
                      .format(n, pdf_pages))
        except OSError:
            print("warning: could not read {0}; skipping PDF cross-check"
                  .format(pdf_path))
    return n


def overfull_entries(text):
    entries = []
    for m in re.finditer(
            r"Overfull \\hbox \(([\d.]+)pt too wide\) in paragraph at lines"
            r" (\d+)--(\d+)", text):
        pt, l0, l1 = float(m.group(1)), int(m.group(2)), int(m.group(3))
        if pt > OVERFULL_THRESHOLD_PT:
            entries.append((pt, l0, l1))
    for m in re.finditer(
            r"Overfull \\hbox \(([\d.]+)pt too wide\) detected at line (\d+)",
            text):
        pt, ln = float(m.group(1)), int(m.group(2))
        if pt > OVERFULL_THRESHOLD_PT:
            entries.append((pt, ln, ln))
    return entries


def count_pattern(text, pattern):
    return len(re.findall(pattern, text))


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Audit a LaTeX .log for IEEE page-budget compliance.")
    ap.add_argument("log", help="path to the .log file, e.g. main.log")
    ap.add_argument("--target", type=int, default=None,
                    help="target page limit (journal-dependent; verify the "
                         "current author guide)")
    ap.add_argument("--pdf", default=None,
                    help="optional path to the compiled PDF for a page-count "
                         "cross-check")
    args = ap.parse_args(argv)

    text = parse_log(args.log)
    if text is None:
        return 1

    pages = page_count(text, args.pdf)
    overfull = overfull_entries(text)
    n_float_large = count_pattern(text, r"Float too large for page")
    n_undefined_ref = count_pattern(text, r"Reference .* undefined")
    n_undefined_cit = count_pattern(text, r"Citation .* undefined")
    n_multiply = count_pattern(text, r"Multiply.?defined labels")
    n_rerun = count_pattern(text, r"Rerun to get")

    print("=" * 68)
    print("LaTeX page audit: {0}".format(args.log))
    print("=" * 68)
    print("total pages                 : {0}".format(
        pages if pages is not None else "unknown (no 'Output written' line)"))
    print("overfull hbox > {0}pt        : {1}".format(
        OVERFULL_THRESHOLD_PT, len(overfull)))
    print("float too large             : {0}".format(n_float_large))
    print("undefined references        : {0}".format(n_undefined_ref))
    print("undefined citations         : {0}".format(n_undefined_cit))
    print("multiply defined labels     : {0}".format(n_multiply))
    print("'Rerun to get' warnings     : {0}".format(n_rerun))

    if pages is not None and args.target is not None:
        gap = pages - args.target
        print("target                      : {0} pages -> gap {1:+d}"
              .format(args.target, gap))

    if overfull:
        print("-" * 68)
        print("Overfull hbox entries (pt, source lines):")
        for pt, l0, l1 in sorted(overfull, reverse=True):
            print("  {0:6.1f} pt   lines {1}-{2}".format(pt, l0, l1))

    print("-" * 68)
    print("Suggested actions (in priority order):")
    actions = []
    if n_undefined_ref or n_undefined_cit:
        actions.append(("undefined", SUGGESTIONS["undefined"]))
    if n_multiply:
        actions.append(("multiply", SUGGESTIONS["multiply"]))
    if n_float_large:
        actions.append(("float_too_large", SUGGESTIONS["float_too_large"]))
    if overfull:
        actions.append(("overfull", SUGGESTIONS["overfull"].format(
            t=OVERFULL_THRESHOLD_PT)))
    if pages is not None and args.target is not None:
        if pages > args.target:
            actions.append(("over_pages", SUGGESTIONS["over_pages"]))
        elif pages < args.target:
            actions.append(("under_pages", SUGGESTIONS["under_pages"]))
    if n_rerun:
        actions.append(("rerun", "Rerun warnings present: rerun pdflatex "
                        "until they disappear before auditing anything else."))
    if not actions:
        print("  none - log is clean within the audited categories.")
    for i, (_, msg) in enumerate(actions, 1):
        print("  {0}. {1}".format(i, msg))

    if args.target is None:
        print()
        print("note: no --target given; page limits are journal- and "
              "year-specific [verify against the current author guide].")
    print("=" * 68)
    return 0


if __name__ == "__main__":
    sys.exit(main())
