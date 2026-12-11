# Check workflow

Which test to run after a change, and what to do with the result. The rules come
from the root [CLAUDE.md](CLAUDE.md) and the "Working rules" in
[HANDOFF.md](HANDOFF.md); if this page and those files disagree, they win.

```mermaid
---
# Explicit class colors at the bottom supplement the theme; changing only
# the theme will not recolor those classes. Light default: export on white.
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the selector/shape contract; Mermaid 12 defaults to neo.
  look: classic
  # ELK is the default; also check a dagre copy, which Mermaid 11 hosts
  # without ELK draw instead. No curve is set: ELK ignores it.
  layout: elk
  # Hex colors are quoted: an unquoted # starts a YAML comment.
  # Set every variable the diagram relies on: hosts such as VS Code pass their
  # own theme colors, and front matter overrides only the keys it names.
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryColor: "#eff6ff"
    primaryTextColor: "#0f172a"
    primaryBorderColor: "#2563eb"
    secondaryColor: "#f1f5f9"
    tertiaryColor: "#f8fafc"
    mainBkg: "#eff6ff"
    nodeBorder: "#2563eb"
    textColor: "#0f172a"
    titleColor: "#0f172a"
    lineColor: "#64748b"
    edgeLabelBackground: "#ffffff"
    clusterBkg: "#f8fafc"
    clusterBorder: "#64748b"
    noteBkgColor: "#fefce8"
    noteTextColor: "#0f172a"
    noteBorderColor: "#a16207"
  flowchart:
    nodeSpacing: 35
    rankSpacing: 55
---
%% Check workflow: which test runs after which change, and what each result
%% leads to. Source: CLAUDE.md and HANDOFF.md "Working rules"; update this
%% diagram when either changes.
flowchart TB
  %% 0. White card behind everything, so the diagram reads on a dark page.
  subgraph SG_CARD[" "]
    %% Repeat the flowchart's direction: dagre turns a wrapper without one.
    direction TB

    %% 1. Steps, in the order they happen. No titled groups: the fix loop
    %% re-enters at the top and would run through a group title (MMD-LAYOUT-09).
    DEV_EDIT_01["Edit files"]
    DEV_KIND_01{"What changed?"}
    TEST_BOTH_01["Run test_lint.py<br/>and test_render.py"]
    TEST_LINT_01["Run test_lint.py"]
    TEST_RESULT_01{"Result?"}
    TEST_REVIEW_01["Look at the screenshots,<br/>then --update with a reason"]
    GIT_PUSH_01["Commit and push,<br/>when asked"]

    %% 2. Which tests a change needs (CLAUDE.md; HANDOFF adds eval/tests).
    DEV_EDIT_01 edge_dev_edit_kind_flow@--> DEV_KIND_01
    DEV_KIND_01 edge_dev_kind_both_flow@-->|"Standard, templates,<br/>tools or eval/tests"| TEST_BOTH_01
    DEV_KIND_01 edge_dev_kind_lint_flow@-->|"Any other<br/>Markdown file"| TEST_LINT_01
    TEST_BOTH_01 edge_test_both_result_flow@--> TEST_RESULT_01
    TEST_LINT_01 edge_test_lint_result_flow@--> TEST_RESULT_01

    %% 3. Results. CHANGED comes only from test_render.py: a known result in
    %% eval/expected.json changed, so a person looks before recording it.
    TEST_RESULT_01 edge_test_result_push_flow@-->|"0 failures"| GIT_PUSH_01
    TEST_RESULT_01 edge_test_result_review_flow@-->|"CHANGED"| TEST_REVIEW_01
    TEST_REVIEW_01 edge_test_review_push_flow@-->|"expected.json updated"| GIT_PUSH_01

    %% 4. Failure: back to the edit, then the same checks again.
    TEST_RESULT_01 edge_test_result_edit_failure@-->|"Failure: fix<br/>and re-run"| DEV_EDIT_01
  end

  %% 5. Node roles: pale fill, dark text, mid-tone border (template colors).
  classDef nodeAction fill:#ecfeff,stroke:#0e7490,color:#164e63,stroke-width:2px
  classDef nodeCheck fill:#f0fdfa,stroke:#0f766e,color:#134e4a,stroke-width:2px
  classDef nodeDecision fill:#f1f5f9,stroke:#64748b,color:#1e293b,stroke-width:2px

  %% Edge meaning: the failure loop is dashed, so it reads without color.
  classDef edgeFlow stroke:#64748b,stroke-width:2px
  classDef edgeFailure stroke:#dc2626,stroke-width:2px,stroke-dasharray:6 4
  classDef groupCard fill:#ffffff,stroke:none

  %% 6. Assignments: keep these synchronized when deleting or renaming elements.
  class DEV_EDIT_01,TEST_REVIEW_01,GIT_PUSH_01 nodeAction
  class TEST_BOTH_01,TEST_LINT_01 nodeCheck
  class DEV_KIND_01,TEST_RESULT_01 nodeDecision
  class SG_CARD groupCard

  class edge_dev_edit_kind_flow,edge_dev_kind_both_flow,edge_dev_kind_lint_flow edgeFlow
  class edge_test_both_result_flow,edge_test_lint_result_flow edgeFlow
  class edge_test_result_push_flow,edge_test_result_review_flow,edge_test_review_push_flow edgeFlow
  class edge_test_result_edit_failure edgeFailure
```

**Legend:** cyan boxes are steps a person or agent takes, green boxes are test
runs, and grey diamonds are decisions. Solid arrows are the normal path; the
dashed red arrow is the failure loop back to the edit.

## What each test covers

| Test | Run with | Covers |
|---|---|---|
| `tools/tests/test_lint.py` | `python3` | The linter against the standard and templates, the render-check page against the guide's appendix, the skill's lint-only report, and links and paths in every doc |
| `tools/tests/test_render.py` | `~/.venv/bin/python` (needs Playwright) | The render check's measures on hand-drawn SVGs, source parsing, and every test, variant and template against `eval/expected.json` |

## Results

- **0 failures:** the change is ready. Commit and push only when the user asks,
  and stage the root `CLAUDE.md` only with the user's approval.
- **Failure:** fix the change and run the same tests again.
- **`CHANGED`** (`test_render.py` only, exit status 3): a known result in
  `eval/expected.json` changed. Look at the screenshots, then run
  `~/.venv/bin/python tools/tests/test_render.py --update` and give each changed
  entry a reason. Review the diff of `eval/expected.json` before committing.

No CI runs these tests: the [CI plan](roadmap/ci-plan-r1.0.1.md) was set aside in
favour of running them locally.
