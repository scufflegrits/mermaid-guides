# Mermaid tools

Tools for [mermaid-standard-r2.0.0](../mermaid-standard-r2.0.0.md). Python 3.9 or
later, standard library only.

## lint_mermaid.py

Checks Mermaid source against every rule the standard marks `Check: lint`.

```text
python3 mermaid/tools/lint_mermaid.py FILE.md [MORE.md ...]
python3 mermaid/tools/lint_mermaid.py --json FILE.md
```

- Reads every ```` ```mermaid ```` block of a Markdown file, or a whole `.mmd` file.
- Prints `file:line: RULE-ID LEVEL message` for each finding, then a count on
  standard error.
- Exits 1 if any MUST rule fails, 2 on a usage error, 0 otherwise. SHOULD
  findings are warnings.
- Reads the rule IDs from the standard and stops with an internal error if it
  would report an ID the standard does not have.

It is a text checker for the syntax the [templates](../templates/) use, not a
Mermaid parser. A clean result means the source follows the standard's written
rules; it does not mean the diagram renders, lays out cleanly, or is correct.
Render it (MMD-VER-01) and review it (MMD-VER-05) as well.

Rules checked by review rather than by the linter, because no text check can
decide them: every rule marked `Check: review` or `Check: render` in the
standard.

## tests/test_lint.py

```text
python3 mermaid/tools/tests/test_lint.py
```

Checks that:

1. every template lints clean;
1. each file in `tests/fixtures/` raises at least the rule IDs listed in its
   `<!-- expect: ... -->` comment;
1. the linter's required theme variables match each template's;
1. every rule the linter can report exists in the standard, and every rule the
   standard marks `Check: lint` is checked.

Run it after changing the standard, a template, or the linter.
