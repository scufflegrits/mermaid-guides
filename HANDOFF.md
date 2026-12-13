# HANDOFF: Mermaid diagram standard

For whoever picks up the Mermaid work next: the user, or a new session. Read
this first, then the Mermaid section of the root `CLAUDE.md`, then
[README.md](README.md). The current state is below; the evidence for every
rule is in [eval/FINDINGS.md](eval/FINDINGS.md), newest first.

## Where things stand (2026-12-06)

- **Released:** standard r2.5.0 and rationale guide r1.1.9, commit `c46266c`,
  pushed to `origin/main`; then r2.5.1 and r1.1.10 (2026-12-06), which add
  lint-only mode (MMD-VER-01, 07; the skill's step 0 and lint-only report) and
  change no drawing rule. Release plan and acceptance conditions:
  [roadmap/r2.5.0-release-roadmap-r1.0.5.md](roadmap/r2.5.0-release-roadmap-r1.0.5.md);
  its earlier revisions are in `roadmap/99_Archive/` (git-ignored).
- **State at release:** lint is clean over every test, variant, and template
  (43 blocks); `tools/tests/test_lint.py` and `tools/tests/test_render.py`
  pass (86 renders, 33 with known results in
  [eval/expected.json](eval/expected.json)).
- **Hosts:** every template and tests 22 to 26 were checked on GitHub (Mermaid
  12.3.0, through secret gists deleted afterwards) and in VS Code 1.149.0
  (Mermaid 12.2.0) on 2026-12-05. No template's diagram has changed since.
  Each template's `Tested` line says where it was last checked.
- **Rules added or changed in r2.5.0:** MMD-LAYOUT-13 narrowed to a class
  composition or aggregation with itself, plus a SHOULD to try dagre when a
  class loop collapses; MMD-LAYOUT-14 (state self-transitions need
  `direction LR` in their block, or dagre in a parallel region); MMD-STY-05
  qualified (`SG_BODY` does not always pull a label onto the card);
  MMD-VER-02 (shared ends; report a crossing that cannot be removed) and
  MMD-VER-04 (every `LOOK` reason).
- **Tools added in r2.5.0:** end names from the source in `render_check.py`,
  shared ends, shallow clips, collapsed loops, `declared_engine` and
  `effective_engine` in its JSON; `tools/tests/test_render.py` with
  `eval/expected.json`; `tools/diag/lifeline_text.py` for sequence text.

## Since the release (to 2026-12-10)

- **Standalone repository** (`b942ecc`): this was once the `mermaid/` folder
  of a larger repository. Current files and tools now use root-relative paths.
  `tools/tests/test_lint.py` (section 7) fails if a current file uses the old
  `mermaid/` layout, a relative link breaks, or a cited `tools/`, `eval/`,
  `templates/`, `scripts/` or `roadmap/` path is missing. FINDINGS and
  the r2.5.0 roadmap keep the old paths as history. `flowchart/` (worked diagrams that
  predate the standard) moved to the ignored `99_Archive/`.
- **State start dot** (PR #1, `b0a511b`): a report that the outer start dot
  was buried mid-diagram was not reproduced. The original diagram is not
  available: it was drawn on another machine by another agent using this
  project. In fixtures, ELK placed the start at the top every time. Only a
  synthetic case under dagre was off (a corner, with a crossed entry arrow).
  Labeling the start arrow stays optional; the guidance is ELK, or compare
  engines when the start is hard to find. Trial notes, measurements and the
  measuring script are in `private/state-start-trial/`. Open: a reader test.
  Do not strengthen the label advice without new evidence.

## The release is closed

The roadmap's "Stop after release" applies: no further broad review round is
planned. Open new work only when a real diagram exposes a consequential
defect, a supported host changes (an `info` block shows GitHub on a new
Mermaid version), or someone chooses a focused improvement. Layout cases that
need visual inspection are expected; record them, do not chase them.

## Known limitations and deferred items

Recorded with evidence in FINDINGS and, for tracked diagrams, in
`expected.json`:

- Test 26 (certificate lifecycle) keeps one crossing on purpose; about 20
  layouts were tried.
- Sequence text: the white halo leaves lifeline specks above, below, and
  between letters (5% of rows on 12.3.0, 19% in VS Code, 4% in review 04's SSO
  diagram). The render check does not measure sequence text; look, or run
  `tools/diag/lifeline_text.py`.
- An arrowed class self-loop can collapse under ELK (variant 27b); the
  original 13 attachment cases were reconstructed, not re-run.
- Variants 28b and 28c (rollout crossings, label outside the card) and 29b
  (Mermaid 11 label overlap) are recorded known results, not fixed.
- Not investigated: ER self-relationships under ELK other than through a
  junction; why GitHub adds margin to tests 22 and 23; the portable
  `render-check.html` still has the older, smaller measure.

## Working rules for this folder

- Diagrams: the `mermaid-diagram` skill, the standard, one template. Lint,
  render, look at both screenshots, review meaning.
- After changing the render check, a template, or a test:
  `~/.venv/bin/python tools/tests/test_render.py`. A `CHANGED` result means
  look at the screenshots, then `--update` and give each entry a reason. After
  changing the linter, standard, templates, or any other Markdown file:
  `python3 tools/tests/test_lint.py` (it checks links and paths in every doc).
- A rule changes only with evidence: a test or variant in `eval/tests/`, then
  a lesson in the guide, then the standard with a version bump (rename the
  file, archive the old one, update references, including the root
  `CLAUDE.md`, the skill, and the claude-guide).
- `private/` is git-ignored: reviewer prompts `prompt01.md` to `prompt04.md`
  and their outputs `review01/` to `review04/`. Never stage it, `scratch/`, or
  unrelated files elsewhere in the repository.
- Secret gists for GitHub checks only with the user's authorization, fictitious
  diagrams only, deleted afterwards. Record host and version in FINDINGS and
  the matrix (`eval/matrix/record.py --rev rX.Y.Z`).
- A commit that changes a file other projects copy (the list in README.md,
  "Used by other projects") and can make a previously clean diagram fail a
  MUST rule says so in its message, for example "Breaking for existing
  diagrams: MMD-LAYOUT-15", so other projects find it with `git log`.
- Commit and push only when the user asks. Stage the root `CLAUDE.md` only with
  the user's approval.

## How to resume

1. `git status` and `git log -3` in the repository root.
1. Run `python3 tools/tests/test_lint.py` and
   `~/.venv/bin/python tools/tests/test_render.py` from the repository root. Both
   should pass; if not, something changed since `c46266c`.
1. Check GitHub's Mermaid version with an `info` block if host behavior
   matters (see [tools/README.md](tools/README.md), "Pinned Mermaid versions").
1. Start from the triggering diagram or host change, not from a new review.
