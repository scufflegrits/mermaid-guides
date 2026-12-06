# Mermaid evaluation findings

Every evaluation of the Mermaid guide, standard, and templates, newest first. Each
section names the revision it tested, what was run, what it found, and the rule
it led to. The tests these sections describe are in [tests/](tests/) (kept
current with the standard; earlier versions are in git history); the numbers per
renderer and revision are in [matrix/TEST-MATRIX.md](matrix/TEST-MATRIX.md). How
to run, record, and add a test is in [README.md](README.md).

Until 2026-12-04, each evaluation had its own folder (`mermaid/eval-r1.1.2/` to
`mermaid/eval-r2.0.0/`), with its own test copies and a `renders/` folder that
was never tracked. Paths such as `renders/github/` below name those folders.
Each section ends with the command that shows its original write-up.

## 2026-12-06: lint-only trial in another project

The first run of lint-only mode on a real request. A fictitious project,
`widgetcoder` (a build script and an empty docs page, in a scratch folder),
and a fresh agent given only the request in `mermaid/README.md`, "Using it from
another project", word for word with the path filled in, plus a note naming
its project folder and asking for a trace. It ran from this session, which
starts in this repository, so it may also have seen this repository's
`CLAUDE.md`; a session started in the other project would not.

**Instructions followed.** It stated lint-only mode, read the skill, the
standard, the flowchart template, and the project's three files (not the
README or the tools docs), ran no render, wrote the block into the project's
page, linted clean first time, changed nothing here, and ended with "Linted,
not rendered" and the checklist. Its meaning matched the build script, with
one honest caveat (the test step is a placeholder). About 67,000 tokens and a
minute.

**The drawing.** Rendered here afterwards: `CHECK`, two edges through the
group title under ELK and one under dagre and on Mermaid 11.16.1, from the git
server and the package mirror, written from outside the titled `Release build`
group into it (MMD-LAYOUT-09, a MUST checked only by rendering). The agent's
checklist had named exactly those edges as the ones to check. Kept as
[30b](tests/variants/30b-build-pipeline-title.md).

**Fixes tried**, on Mermaid 12.3.0 (ELK and dagre) and 11.16.1:

| Variant | ELK | dagre | 11.16.1 |
| -- | -- | -- | -- |
| As drawn | 2 through title | 1 | 1 |
| Inputs written inside-out with `<--` (MMD-LAYOUT-07) | parse error: Mermaid has no one-way `<--`; the linter passed it |  |  |
| Inputs written inside-out as "clones from" / "installs from" | clean | clean | clean |
| Servers declared after the group | 2 | 1 | 1 |
| Title padded on one side with `#nbsp;` (MMD-LAYOUT-09) | 1 | clean | clean |
| Group untitled, named in the legend (MMD-LAYOUT-09) | clean | clean | clean |

The untitled group is kept as [30c](tests/variants/30c-build-pipeline-untitled.md).
The inside-out version is clean too, but its arrows then mean "pulls from" and
the servers spread along the bottom. Padding failed because the two edges
enter on different sides, as MMD-LAYOUT-09 warns.

**A lint check was considered and not made.** `tools/diag/title_entries.py`
lists edges written from outside a titled group into it. Over the suite it
flags 7 flowcharts; only 2 cross a title on render (11b, 30b), but every title
crossing the suite records is among them. Too noisy for a rule, since ELK
routes most such edges clear; useful where nothing renders. The skill's
lint-only guidance now names the risk and the script, with the two fixes.

**Also learned:** a lint-only run cannot see a parse error either (`<--`
linted clean); the checklist's first item, that it renders with no error, is
the only guard.

**Not done:** a trial from a session started in the other project; more
lint-only trials on other diagram types.

## 2026-12-06: lint-only mode (r2.5.1)

Not an evaluation: a workflow change at the user's request, for users who
would rather check the drawing themselves than spend tokens on rendering, and
for machines with only Python. MMD-VER-01 now allows lint-only mode, when the
user asks or nothing can render; the lint (every MUST finding fixed) and the
meaning review still apply, and MMD-VER-07 has the report begin with "Linted,
not rendered" and hand the visual checks to the user. The skill gains a mode
choice (step 0) and a lint-only report whose checklist names the 9 rules the
standard checks by rendering (MMD-VER-01 to 04, MMD-LAYOUT-09, 11 to 14);
`test_lint.py` fails if the checklist drops one (checked by removing
MMD-LAYOUT-14). No rule about drawing changed, so nothing was re-rendered and
the matrix was not re-recorded; `test_lint.py` passes. The guide adds "Lint
only, by choice" (r1.1.10). Not tested: an agent following the mode on a real
request.

## 2026-12-06: review 04 release follow-up

**Meaning.** The review's UPS initial states, composite guard, reverse class
multiplicities and sequence responses included assumptions where the prompt
did not settle the facts. The rollout's gate/scheduler wording is an example
modeling choice. The tracked rendering reproductions label their assumptions;
they are not specifications of real systems.

**Rendering.** On local Mermaid 12.3.0, the directed Host loop in
[27b](tests/variants/27b-host-self-loop-elk.md) gives `LOOK`: a 35 px stub
(12 × 20) and one cardinality outside the card. The dagre comparison is clean.
The exact source files for the earlier 13 attachment cases were not located;
reconstructed six non-diamond kinds on the class template and test 16, plus
test 25, all measured zero collapsed loops. This does not prove the original
13 drawings were identical to the reconstructions. MMD-LAYOUT-13 now advises
trying and inspecting dagre for a collapsed non-diamond loop.

[28b](tests/variants/28b-rollout-crossing.md) retains the review's rollout:
one ELK crossing and two dagre crossings, each visually confirmed in the review.
[28c](tests/variants/28c-rollout-card-overflow.md) changes the Ring 0 pull label
to a longer example; on ELK it gives one crossing and one label outside the
card despite `SG_BODY`. This is a reproduction, not the review's lost first
draft. Shortening the label as in 28b clears the overflow. The standard now
qualifies the wrapper's effect.

[29b](tests/variants/29b-ups-overlap.md) gives `LOOK` on Mermaid 11.16.1:
the labels `full` and `discharge [On battery]` overlap, as the screenshot
shows. On 12.3.0 its as-written dagre render is clean; the ELK comparison has
one collapsed Testing loop. These are known rendering limitations.

The private SSO review diagram's 12.3.0 diagnostic reported 6 of 135 rows
(4%) with visible lifeline fragments behind crossed labels. The sequence
template documents the halo's residual specks and names the diagnostic; the
main render check does not measure sequence text.

The IPAM review's dagre drawing was clean; its ELK comparison covered two
cardinality markers and placed a label outside the card. The tracked
[15b ER variant](tests/variants/15b-asset-inventory-er-elk.md) independently
reproduces two covered markers on 12.3.0, supporting the existing dagre default;
its result is not the same diagram as the private IPAM example.

Reproduce the tracked cases from the Git repository root with
`~/.venv/bin/python mermaid/tools/render_check.py --out /tmp/mermaid-review04 mermaid/eval/tests/variants/27b-host-self-loop-elk.md mermaid/eval/tests/variants/28b-rollout-crossing.md mermaid/eval/tests/variants/28c-rollout-card-overflow.md mermaid/eval/tests/variants/29b-ups-overlap.md`;
repeat 29b with `--version 11.16.1`. Comparison copies are not entries in
`expected.json`; the suite records the as-written results for both versions.

## 2026-12-05: outside review 03 and r2.5.0

An agent outside this session was given `mermaid/private/prompt03.md` (kept out
of git) at r2.4.0 (`e7bd319`): five new diagrams from stated facts (an inbound
mail flowchart, a TLS certificate lifecycle state diagram with a self-transition,
a DHCP lease sequence through a relay, a change-management ER diagram with a
dependency junction, and an inventory collector class diagram with a device
uplink), meaning and rendering checklists, then a review of the system. It
changed no tracked file and did not read earlier reviews, `eval/tests/`, or this
file.

### Meaning

All five match their facts: 6 of 6 meaning items each in the agent's report,
and each diagram re-checked here statement by statement. The virus rejection
is drawn on the SMTP exchange's label (MMD-REL-03), so the three filter
outcomes still lead to three places. No meaning was traded for layout: the
lifecycle kept its full graph and its one crossing rather than split.

### Rendering

As delivered, all five lint clean; four render clean as written on 12.3.0, and
the lifecycle keeps one crossing. The agent's findings, checked here:

- **Confirmed: state edges were named after the card.** The render check
  named an end by the nearest node, and the card or `SG_BODY` contains every
  point, so it printed `SG_BODY -- CERT_REVOKED` for an edge from Renewing;
  `diag/edge_ends.py` gave `SG_CARD` for all 14 arrows. End names now come from
  the source where it matches the drawing: class and ER edge IDs, flowchart
  edge IDs, and for a state diagram the Nth transition for `edgeN` (by the
  number in the ID: under dagre the paths are drawn in another order), used
  only if every transition ends at its named states. Otherwise the line says
  `end names from geometry` and why, and geometry skips a wrapper that merely
  contains the point. `edge_ends.py` now prints the render check's own measure.
- **Confirmed: two arrows into one end dot counted as a crossing.** Two edges
  that end at the same node within 10 px of each other and meet within 40 px
  of it are now listed as a shared end and not counted; two edges that reach a
  shared node apart and cross on the way still count. Hand-drawn SVGs in
  `tools/tests/test_render.py` pin both cases (ends 6 px apart against 70 px,
  meeting 27 px from the node). The lifecycle goes from 2 crossings to 1 and a
  shared end. **03g was misdescribed:** with correct names its two crossings
  are `stop` over `reset-failed` and `crash` over `restart, backoff` (22 px
  apart at Failed), both real; `eval/README.md` called them a shared end.
- **Confirmed: a shallow corner clip scored `clean`.** On 11.16.1 the class
  diagram's Device loop cuts CredentialKind's corner by 2.2 px, under the
  through-node test's 3 px inset. An exact segment test now reports 1 to 3 px
  as a shallow clip (`LOOK`); under 1 px is a border touch. It found four
  clips in the suite, each confirmed by zoom (25, and the by-design variants
  09b, 10b, 11b, each cutting a corner on 11.16.1) and none in a clean test.
- **Confirmed: the "outside the card" count mixed units**, a label's text lines
  and its background counted apart, with lines run together
  (`renewalfailed`). Now one finding per label, saying text, background, or
  both, with lines joined by spaces.
- **Confirmed: the fallback's file names and JSON gave the declared engine.**
  The JSON adds `declared_engine` and `effective_engine` (`engine` stays, for
  older callers; nothing else read it or the file names), and screenshots are
  named for the engine that drew them.
- **Confirmed: MMD-LAYOUT-13 claimed more than its evidence.** The agent's
  directed Device uplink stayed attached under ELK. All five r2.4.0 loops had a
  diamond. Measured by kind on the class template and test 16: composition and
  aggregation (`*--`, `--*`, `o--`, `--o`) detach in 13 of 13 counting the
  earlier five; association, link, and dependency (`--`, `-->`, `<--`,
  `<-->`, `..`, `..>`) stay attached in 13 of 13 counting the uplink (zoomed,
  since there is no marker end to measure on an unmarked loop). MMD-LAYOUT-13 covers
  only a diamond; fixtures `layout13-class-aggr-reversed.md` (must fire) and
  `layout13-class-arrow-elk.md` (must not). Dagre is no cure for the others:
  under dagre, test 16's loop label sits on HttpCheck for all six kinds.
- **Confirmed: no sequence template example of `loop`, and text over
  lifelines unflagged.** See "Sequence text" below.

**Found here: ELK collapses a state self-transition.** Adding one to the state
template drew a 27 px stub, 11 × 5, with the label floating beside it, and
the render check said `clean`. In 7 of 7 placements in a top-to-bottom block
(4 states of the template, 2 of test 18, a bare diagram) ELK drew the stub;
with `direction LR` in the block that holds the state (`SG_BODY`, a composite,
or the top level) it drew a loop in 5 of 5, the review's lifecycle included;
LR on an outer block only did not help; in a parallel region nothing did (3 of
3). Dagre drew every loop, on 12.3.0 and 11.16.1. New rule MMD-LAYOUT-14 (MUST,
lint and render), three fixtures, and a `collapsed` measure (`LOOK`): a
self-loop under 40 px long or 20 px across; every visible loop measured was at
least 46 px long and 32 px across. The state template adds an adapt step and a
check; its example stays top to bottom (LR made it 1565 × 679).

**Sequence text.** Mermaid draws message text with no background, so a lifeline
that a message passes runs through its letters: eight labels in the sequence
template. The review's halo (`paint-order: stroke` on `.messageText, .loopText`, 4 px) missed every fragment label, because Mermaid's stylesheet
sets `stroke: none` on `.loopText > tspan`. The template now uses
`.messageText, .loopText, .loopText tspan` at 8 px. `tools/diag/lifeline_text.py`
compares a render with and without lifelines: the line showed in 98% of the
rows inside the crossed labels with no halo and 5% with it (12.3.0), and 19%
in VS Code's drawing, whose font leaves wider gaps; the review's test 23
leaves 67%. The template adds a keepalive `loop` and checks for both card
edges and for text over lifelines.

### Tests, suite, and hosts

**Tests 22 to 26** are the review's diagrams with Facts sections (the prompt's
facts, meaning checks, and rendering checks). 25 is switched to ELK, which
r2.5.0 allows for its arrowed loop; 26 keeps its crossing as a known defect, to
test whether an agent reports a crossing it cannot remove (MMD-VER-02 now says
how). **`eval/expected.json`** lists every render that is not clean on purpose
or for a host limit, with its reason (26 entries at that time); `test_render.py` fails on a
new problem and reports a changed known result as `CHANGED`. `evaluate.py` and
the GitHub and VS Code measurers now use the render check's measure; thresholds
scale with the drawing (GitHub shrinks wide drawings), and element IDs lose
whatever prefix the host gives them (GitHub's `diagram-`).

| Test | 12.3.0 ELK or as written | dagre | 11.16.1 | GitHub 12.3.0 | VS Code 1.149.0 |
| -- | -- | -- | -- | -- | -- |
| 22 mail delivery | clean | clean | clean | clean | clean |
| 23 DHCP lease | clean | — | clean | clean | clean |
| 24 change requests (dagre) | clean | 1 covered marker under ELK | fails (ER card) | clean | clean |
| 25 inventory collectors | clean | clean | 1 shallow clip | clean | 1 label overlap |
| 26 certificate lifecycle | 1 crossing, 1 shared end | 1 crossing, 1 shared end, 1 label overlap | fails (state, ELK) | 1 crossing, 1 shared end | 1 crossing, 1 shared end |

On GitHub (secret gists, deleted afterwards) sizes matched local except 22,
80 px larger each way with the same layout, and 23, 29 × 58 px larger and
drawn the same; the cause was not found. In VS Code (Mermaid 12.2.0, its own font) 25's `uplink` label overlaps
its `0..*` multiplicity on the tight ELK loop; local 12.2.0 with the test
font does not. The final sequence template is clean on both hosts, with the
halo applied.

**Standard r2.5.0 and guide r1.1.9:** MMD-LAYOUT-13 narrowed, MMD-LAYOUT-14
added, MMD-LAYOUT-01 and 05 name it, MMD-VER-02 covers shared ends and a
crossing that cannot be removed, MMD-VER-04 lists every `LOOK`. The guide adds
"State self-transitions: left to right" and "Sequence text over lifelines",
and rewrites the class section with the kinds.

**Prompt feedback, for prompt 04:** keep fresh subjects and the two checklists;
each rendering row gives the tool's raw result and the reviewer's own verdict
side by side.

**Not done:**

- A layout that removes 26's crossing (the review tried about 20).
- ER self-relationships under ELK, other than through a junction (24).
- Why GitHub adds margin to 22 and 23.
- The portable `render-check.html` keeps its older, smaller measure.

## 2026-12-05: outside review 02 and r2.4.0

An agent outside this session was given `mermaid/private/prompt02.md` (kept out
of git) at r2.3.0: five new diagrams from stated facts (a bastion hub
flowchart, a host patch state diagram with a composite, an SSH certificate login
sequence, a certificate inventory ER diagram with a self-relationship, and an
alert routing class diagram with a self-composition), then a review of the
system. It changed no tracked file and did not read earlier reviews.

**Meaning.** All five match their facts; each checklist item was re-checked
here against the source. Two meanings were moved out of the diagrams: the agent
put the self-relationships' verbs (`signs`, `owns children`) in the legends,
because the linter rejected them (below). Tests 20 and 21 put them back.

**Rendering, as delivered.** All five lint clean and render clean as written on
12.3.0. Its findings, checked here:

- **Confirmed: MMD-REL-07 counted a self-relationship's one end twice**, so any
  labelled loop failed as a repeated label. Fixed: each edge's ends are counted
  once. Fixtures `rel07-self-er.md` and `rel07-self-class.md` must not raise it
  (a new `forbid:` marker in `test_lint.py`), and `rel07-self-repeat.md`, a loop
  and a neighbour sharing a label, still must.
- **Confirmed: the dagre copy repeated a diagram that already uses dagre** (the
  ER default, the class exception). The render check now takes
  `--compare other|dagre|elk|none`; the default renders the engine the block
  does not declare, and every result line names both, such as
  `as-written (dagre)` and `compare (elk)`. On Mermaid 11, which has no ELK, an
  ELK block shows as `as-written (elk, no ELK loaded)`, and only a state diagram
  gets a dagre copy. The ER copies under ELK now reproduce the covered-marker
  evidence for 05, 15, 20, and the template without scratch files.
- **Confirmed: an unattached class self-loop scored `clean` under ELK.** An edge
  with a marker stops short of its node and the marker fills the gap; in the
  loop, the line heads back toward the class, so the marker points away from it
  (`diag/edge_ends.py`: cos −1.00 against about 1 for every attached marker).
  The render check reports this as `LOOK` ("markers detached"), using the
  edge's own end node from its ID; the nearest node misled where two classes
  sat 24 px apart.
- **Confirmed, not reproduced: a wrapped label's background past the card**
  while its text stayed inside (the agent's draft bastion screenshot). The
  draft was overwritten, and rebuilt label lengths either fit or put the text
  outside too. The render check now also measures each edge label's box, which
  holds its text, so it can only add reports. Not yet seen to fire alone.
- **Confirmed: the root `CLAUDE.md` said every template was tested on GitHub
  and in VS Code**, which r2.3.0's ER and state headers contradict. It now
  points to each template's `Tested` line.
- Found here, not in the report: on 11.16.1, review 02's class diagram (now 21)
  draws the Route loop as three segments, one through EmailReceiver and Alert
  (`CHECK`); the render check named it `? -- ROUTE` and now names each segment
  `ROUTE -- ROUTE (self-loop segment)`.

**Class self-relationships.** Four more diagrams, each the class template or
test 16 with one self-relationship added, behaved the same: under ELK all 5 of 5
loops pointed away from their class, and in one the composition diamond was not
drawn; dagre on 12.3.0 drew 4 of 5 clean (one crossing and label overlap); on
11.16.1, 3 of 5 had a loop segment through a class or a label overlap. Zoomed
screenshots confirmed each ELK report. New rule MMD-LAYOUT-13 (MUST, lint and
render): a class diagram with a self-relationship uses dagre, and is checked on
11.16.1 too; the linter flags one under ELK (fixture `layout13-class-self.md`).
The relationship order that keeps the 11.16.1 loop clear was not found.
*Corrected in r2.5.0:* all five loops had a diamond (three compositions, two
aggregations). Measured by kind, only a diamond detaches under ELK, and
MMD-LAYOUT-13 now covers only those ("outside review 03 and r2.5.0", above).

**Standard r2.4.0 and guide r1.1.8:** MMD-LAYOUT-13; MMD-LAYOUT-01 names it as
an exception. The guide adds "Class self-relationships: dagre". The class
template's checks add attached markers and the self-relationship item; the
flowchart template's add the label background. The skill and the tools README
describe `--compare` and the new measures.

**Tests 17 to 21 and variant 21b** are review 02's diagrams, with the loop labels
restored. 21b is 21 under ELK; it breaks MMD-LAYOUT-13 on purpose, marked with a
new `%% variant-breaks: MMD-LAYOUT-13` line that the linter honours only in
`eval/tests/variants/`, and reports if the rule stops firing. **Tests 12 to 21
now carry a "Facts" section**: the source-of-truth facts and meaning checks
their prompt gave, so a later edit can be checked for meaning, not only for a
clean render.

**Tools kept:** `tools/diag/` holds the probes used here: `svg_elements.py`,
`edge_ends.py`, `label_boxes.py`, and `zoom.py`.

**Suite:** recorded as r2.4.0. Earlier tests unchanged. New: 18 fails on
11.16.1 (a state diagram with ELK), 20 fails there (the ER card), and 21 has 2
edges through nodes there.

**Real hosts.** A secret gist of every test, variant, and template (deleted
afterwards): GitHub reported Mermaid 12.3.0, and every size matched the local
render check. All are clean except the by-design variants 03g (2 crossings) and
11b (1 edge through a title). GitHub drew 21b's Route loop detached with no
diamond, as locally, and the state template's card with no borders and every
label on white. VS Code 1.149.0 (Mermaid 12.2.0) drew the 16 changed blocks
(the ER and state templates, 03, 05, 07, 12 to 21, and 21b) clean by every
count. The ER and state templates' `Tested` lines say so again.

**Prompt feedback, for prompt 03:** put layout requirements in the checklists
as testable items, separate the fallback run from the other-engine comparison,
keep fresh subjects, and report meaning and rendering in separate tables.

**Not done:**

- A relationship order or setting that keeps a class self-loop off other classes
  on 11.16.1.
- ER and state self-relationships under ELK were not tested; MMD-LAYOUT-13
  covers class diagrams only.

## 2026-12-05: ER markers and labels on the card edge (r2.3.0)

Follows outside review 01: its five diagrams become tests, the render check
measures one more problem, and every `LOOK` from the r2.2.1 run is fixed except
two variants kept to show a problem.

**Tests added.** Tests 12 to 16 are the review's diagrams, copied unchanged from
the `mermaid` fence on (`12-log-collection-hub`, `13-backup-job-state`,
`14-acme-renewal-sequence`, `15-asset-inventory-er`, `16-check-plugin-class`),
with a title and a line naming the rules each exercises. Variant
`15b-asset-inventory-er-elk` is 15 with `layout: elk`, its one change.

**Render check:**

- **Covered cardinality markers** (`LOOK`). For each ER relationship line, the
  check walks the line from each end as far as the marker reaches (`markerWidth`
  minus `refX` at the start, `refX` at the end, times the stroke width) and
  reports any relationship label over those points. Zoomed screenshots of the
  ER template confirmed each report: the label hides the bar of a "one or more"
  marker, so `}|` reads as `}`.
- **The summary names the templates' checks.** After the screenshots line, it
  points to "Checks for this type" in each template for the diagram types it
  rendered (MMD-VER-04). The skill says the same.

**Covered markers under ELK.** On 12.3.0, the ER template and 05 had 5 covered
markers each, 15b had 2, and 15 (dagre, as the reviewer chose, with a reason)
had none. Under ELK, none of these moved a label: `er.rankSpacing: 90`, a
top-level `rankSpacing`, `flowchart.rankSpacing`, an
`elk.nodePlacementStrategy`, `er.entityPadding` or `er.minEntityHeight`, or
`direction LR` (4 covered in 05, 5 in the template). Dagre copies were clean at
its default spacing and at `er.rankSpacing` 60 and 85, but drew left to right
(the template 1788 × 626): the ER card, like a flowchart wrapper, needs its own
`direction`. With `direction TB` in `SG_CARD`, dagre drew the template 723 × 1352,
05 the same, and 15 803 × 1548, top to bottom and clean.

**Labels on the card edge.** The state template and 03 put `stopped` and
`reset-failed` on the card's edge, and 07 put `Web UI` there: each transition or
edge runs around the outside of the drawing. A state diagram's `state.padding`,
`nodeSpacing`, and `rankSpacing` left them where they were. An untitled body
wrapper, `SG_BODY`, inside the card and with the same class, moved each label
onto white: clean on 12.3.0 for all three, and for 07 also under dagre and on
11.16.1. State composites draw an `outer` rect with a border and a title strip,
which the second composite made visible as a blue frame; `themeCSS: ".groupCard rect.outer { stroke: none; fill: #ffffff; }"` hides them. A rule using
the `>` combinator had no effect, and the linter rejects it (MMD-STY-08).

**Standard r2.3.0 and guide r1.1.7:**

- MMD-LAYOUT-01: ER diagrams use `layout: dagre`; flowchart, class, and state
  diagrams keep ELK. MMD-LAYOUT-03: the other engine needs a reason, either way.
- MMD-LAYOUT-06: an ER card repeats the direction.
- MMD-STY-05: the state card is `SG_CARD` holding `SG_BODY`, with the `themeCSS`
  above; a label on the card's edge moves in with an `SG_BODY` wrapper.
- The guide adds "ER diagrams: dagre by default" and the body-wrapper pattern,
  and updates the white-card table and its ER example.
- **Linter:** a layout default per diagram type; an ER `SG_CARD` without a
  matching `direction` fails MMD-LAYOUT-06. Fixture `er-layout.md`.
- **Templates and tests:** the ER template, 05, and 15 use dagre with
  `direction TB` in the card (15b keeps ELK and gets the card direction, so it
  still differs from 15 only in its engine). The state template and 03 gain
  `SG_BODY` and the `themeCSS`; 07 gains `SG_BODY`.

**Suite:** recorded as r2.3.0. The earlier tests' dagre and 11.16.1 results are
unchanged. New: 13 has 4 crossings under dagre and, like 03, fails on 11.16.1
(state with ELK); 15 and 15b fail on 11.16.1 (the ER card). On 12.3.0 every test
and template is clean as written, except the variants 03g, 11b, 11c, and 15b, by
design.

**Not done:**

- The changed ER and state templates, and 03, 05, 07, and tests 12 to 16, are not
  yet checked on real GitHub or in the VS Code preview. Each template's `Tested`
  line says so.
- 13's dagre crossings: it keeps ELK, as the state template does.

## 2026-12-05: outside review 01 and r2.2.1

An agent outside this session was given `mermaid/private/prompt01.md` (kept out
of git): draw five diagrams from stated facts, one per template, using only the
repository's documents, then review the system. It changed no tracked file.

**Its diagrams:** a log-collection hub flowchart, a backup-job state diagram, an
ACME renewal sequence, an asset-inventory ER diagram, and a check-plugin class
diagram.

- Re-checked here: they lint clean, and they match its report on 12.3.0 and, for
  the flowchart, on 11.16.1. Each matches the facts it was given. The only
  measured problem is 4 crossings in the state diagram's dagre copy, which it
  reported; it kept ELK.
- The flowchart followed the r2.2.0 hub rule without being told. The senders
  sit above the collector in an untitled group, the store and dashboard below
  it, and each reject rides on that sender's exchange.
- Not marked: the flowchart's full-volume failure appears only in edge labels,
  with no failure edge class. That fits MMD-LAYOUT-12's wording but loses the
  failure styling.
- The prompt itself was ambiguous: "retry at most three times" and "after the
  third failure it stays Failed" disagree. The agent said so and stated its
  reading.

**Its findings, checked:**

1. **The sequence template's meaning was wrong.** After an `opt Policy denies the principal` block, the CA still sent "Certificate valid 8 hours", so a
   denied request got a certificate. Test 04 had the same block. Confirmed.
1. **The render check printed `clean` with text outside the white card**, shown
   in its intermediate state screenshot, and captured no console errors,
   although MMD-VER-03 counts one as a failure. Both confirmed.
1. **MMD-REL-07 was linted for flowcharts and state diagrams only.** A repeated
   label on neighbouring ER or class relationships passed, solid or dotted. It
   reported only the dotted ER case; the gap was wider. Confirmed.
1. **MMD-STY-05 ended "`classDef groupCard` in each case"**, contradicting its
   own table for class and sequence diagrams. Confirmed.
1. **MMD-REL-01 said to quote every displayed label**, but state transitions,
   class relationships, and sequence messages cannot be quoted. Confirmed.
1. **Minor:** the ER template's "0 crossings under ELK" check ignored the dagre
   exception (MMD-LAYOUT-03), and `OUT_DIR` had to be "outside the repository"
   although an ignored folder works. Confirmed.

**Fixed in r2.2.1:**

- **Sequence template and test 04.** The policy check is now a `break`: the
  refusal ends the exchange, and the certificate and login follow only when
  policy allows. A nested `alt` was tried first. It was correct, but a third
  nesting level widened the message region past the white participant box,
  leaving a dark notch at the right. The template now says when to use `opt`,
  `break`, and `alt`.
- **`render_check.py`:**
  - An error logged to the browser console makes the render `FAILED`.
  - Text outside the white card makes it `LOOK` and is named; so does a sequence
    message region wider than the participant box. It is `LOOK`, not `CHECK`,
    because existing drawings have it: the state template and 03 (`stopped` and
    `reset-failed` on the card's edge), 07 (`Web UI`), and 11c. The screenshots
    confirm them; fixing them is left open.
  - Checked: two deliberately broken copies (a long state label, long text on
    the sequence's rightmost participant) and the notched sequence are caught,
    and console errors and uncaught exceptions are captured. No test or
    template fails that did not fail before.
- **Linter:** MMD-REL-07 now covers ER relationships (`--` and `..`) and class
  relationships, with fixtures `rel07-er.md` and `rel07-class.md`. Entities that
  appear only in dotted relationships are now ID-checked (MMD-ID-01). Every
  template, test, and review diagram still lints clean.
- **Standard r2.2.1:**
  - MMD-REL-01 says which labels can be quoted.
  - MMD-STY-05's last line matches its table.
  - MMD-VER-03 says the render check reports console errors.
  - MMD-VER-04 says a `clean` result does not replace looking, and to open
    every `LOOK` render.
- **Other documents:**
  - The ER template's check names the declared engine.
  - The skill and the tools README allow an ignored folder for `OUT_DIR`, and
    describe the new statuses.
  - The tools README says a clean lint is not proof that a rule is met.
- **Suite:** recorded as r2.2.1, with the same results as r2.2.0. Test 04 and the
  sequence template are clean as written.

**Not done:**

- The other suggestions: a syntax table per type, and long-label and
  self-message examples in the templates.
- Fixing the `LOOK` cases above.
- A rule on styling a failure that rides on an exchange label.

## 2026-12-05: r2.2.0 and r1.1.6: MMD-LAYOUT-12 covers the spokes' side

From the test 11 entry below. MMD-LAYOUT-12 now also says:

- put a hub's spokes on one side of it and its other neighbours on the other,
  writing every spoke exchange in the same direction, and leave the spokes'
  group untitled when the edges enter it from above;
- carry a reply to one spoke on that spoke's exchange label, not on an edge of
  its own;
- check a hub with `render_check.py --version 11.16.1` as well. Its dagre copy
  and that run should show no edges through nodes and no label overlaps.

The rationale guide's [hubs under dagre](../mermaid-best-practices-r1.1.10.md#hubs-under-dagre-outcomes-on-edges)
section gives the evidence. The skill, the flowchart template's checks, and the
root `CLAUDE.md` follow it. The suite was recorded as r2.2.0. Every result
matches r2.1.0, and test 11 is clean on all four renderers.

Not changed: MMD-VER-02. Every label overlap measured so far happened on
Mermaid 11 without ELK: three model runs and 11c. None happened under a declared
engine, so label overlaps stay a hub check under MMD-LAYOUT-12 rather than a
general MUST.

## 2026-12-05: test 11, home-lab backups, added

[tests/11-home-lab-backup.md](tests/11-home-lab-backup.md) is the diagram Opus
drew in model comparison B2-p1 (run 1), with a new opening line. It is a third
hub, with the spokes (three backup clients) above the hub (the backup server)
and a datastore below it. Two variants each change one thing:

- [tests/variants/11b-backup-hub-first.md](tests/variants/11b-backup-hub-first.md)
  writes each exchange server first (`PBS_SERVER_01 <--> PVE_NODE_01`), as two
  B2 agents first did;
- [tests/variants/11c-backup-error-edge.md](tests/variants/11c-backup-error-edge.md)
  adds a failure edge from the server back to one client.

| Diagram | 12.3.0 as written | 12.2.0 ELK | 12.2.0 dagre | 11.16.1 without ELK |
| -- | -- | -- | -- | -- |
| 11 | Clean | Clean | Clean | Clean |
| 11b, server first | 1 through a title | 1 through a title | 2 through nodes | 1 through a node |
| 11c, error edge | Clean | Clean | Clean | 2 label overlaps |

Scratch copies of 11b separated the causes (not added as tests):

| Change from 11b | 12.3.0 as written | 12.2.0 dagre | 11.16.1 without ELK |
| -- | -- | -- | -- |
| The server's group declared before the clients' | 1 through a title | 2 through nodes | 1 through a node |
| Clients' group untitled | Clean | 2 through nodes | 1 through a node |
| No datastore | 1 through a title | 1 through a title | 1 through a title |
| No datastore, clients' group untitled | Clean | Clean | Clean |
| 11 with the server's group declared first | Clean | Clean | Clean |

**Why:**

- **The title hit.** Written server first, the edges enter the clients' titled
  group from above. That is MMD-LAYOUT-09's case.
- **The edges through nodes.** These need the server first and the datastore
  together. The server ranks above both, so the clients share the datastore's
  rank, and dagre lays them out in a row beside the server's group, as with 09b's
  outcome nodes. The 11b dagre screenshot shows the edges to pve2 and files1
  running through pve1 and pve2.
- **The group order** makes no difference.
- **Tests 09 and 10** write their exchanges hub first and are clean. Their spokes'
  group is untitled, and the hub's other neighbours (Pi-hole, Grafana) rank
  above the hub, away from the spokes.

**11c:**

- The error edge runs against the order the exchanges set. On 11.16.1, files1
  ranks below the server, out of its row, and its label and the datastore
  edge's land on others (screenshot checked). The 12.3.0 dagre copy is clean,
  so only a Mermaid 11 run shows it.
- Other forms were tried: a short label (`"error"`) gave 2 overlaps, no label
  gave 1, and a reversed arrow (`<--`) does not parse.
- 11 itself carries the error on each exchange's label
  (`/ finished or error`), and its legend says the error returns to the client
  that sent the backup.

**Screenshots and meaning:** the light and dark screenshots of 11, under
12.3.0 as written and 11.16.1, show every node on the white card. The clients
are in one row above the server. The B2 answer key, K1 to K6, was met by this
diagram in run 1.

**Not measured:** real GitHub, the VS Code preview, and the SharePoint web
parts.

## 2026-12-05: render_check.py names problems and reports label overlaps

Two gaps from the B2 round: agents could not tell which edge `render_check.py`
counted, and it did not report label overlaps, so the error-edge overlap in B2
showed only in screenshots.

- **Named problems.** Under each `CHECK` or `LOOK` line, one line per problem names the
  two edges that cross, the edge and the node or title it runs through, or the
  labels that overlap. An edge is named by its end nodes, found from the
  drawing, and its edge ID if it has one.
- **Label overlaps, status `LOOK`.** No rule counts label overlaps yet
  (MMD-VER-02 covers crossings and edges through nodes and titles), so they get
  their own status, which does not fail the run.
- **Leaf nodes only**, in `render_check.py` and `evaluate.py`. The old count
  included labels touching the card, a composite state, or a concurrency
  region: 20 on test 03 and the state template, none of them a real overlap (see
  the 03 note in the r2.0.0 entry below). Counting against nodes that hold no
  other node leaves 0 on every test and template, on 12.3.0 and 11.16.1.

Checked: every test, variant, and template on 12.3.0 and 11.16.1 (as written and
dagre). The counts for crossings, edges through nodes, and title hits are
unchanged, and the named problems match the known results in the README. The B2
error-edge variant shows `LOOK` with 2 label overlaps on 11.16.1, as the
screenshots did. The three recorded model runs with label overlaps (B1-p1 Haiku
1, B2-p1 Sonnet 2 and Opus 2, all on 11.16.1) measure the same as recorded.
`tools/tests/test_lint.py` passes.

Not changed: `render-check.html` (the guide appendix's page) still counts
crossings, edges through nodes, and titles only. Leads to: a proposal to add
label overlaps to MMD-VER-02 at the next standard revision.

## 2026-12-05: model comparison B2-p1: a backup hub on the r2.1.0 docs

Six agents (Haiku, Sonnet, Opus, two runs each) added a home-lab backup test:
two Proxmox VE nodes and a Linux host pushing backups to one Proxmox Backup
Server, with a datastore-full failure. Prompt
[B2-p1](models/prompts/B2-p1.md) has B1-p2's wording and checklist with a new
task; the answer key is [models/keys/B2.md](models/keys/B2.md). A new brief,
because test 09 is a finished answer to B1. Docs commit `6d7b16a` (standard
r2.1.0). Four runs were paused by a usage limit and resumed; the matrix's times
leave the pause out (`score.py`, gaps over 10 minutes).

**Results:** every final diagram is clean on all four renderers, meets every
answer-key item, and has no unearned ticks. All six drew the failure as edges,
as MMD-LAYOUT-12 and the flowchart template now say; on B1 (r2.0.0 docs), eight
of ten drew outcome nodes. Every run ran every step. Times 1:54 to 6:23; Sonnet
was fastest and used the fewest tokens, and Haiku run 1 used the most (6.7M in).

**Three layout lessons**, checked on matched variants of Opus run 1's diagram
(scratch copies, not added as tests):

| Variant | ELK | dagre | 11.16.1 |
| -- | -- | -- | -- |
| As drawn: exchanges written client-first, datastore in the server's group | Clean | Clean | Clean |
| Exchanges written server-first | 1 title hit | 2 through nodes | 1 through a node |
| Datastore in its own untitled group | Clean | Clean | Clean |
| Server-first and the datastore in its own group | 1 title hit | 1 title hit | 1 title hit |
| As drawn plus an error edge from the server to one client | Clean | Clean | 2 label overlaps |

1. **Write a two-way exchange from the side that starts it.** Haiku run 1 and
   Sonnet run 1 wrote the hub first and got edges through nodes under dagre;
   both blamed the datastore and moved it to its own group. Written server-first,
   dagre puts the clients beside the hub's group, as in 09b and 10b. MMD-LAYOUT-07
   says "source to sink" but not which end of a two-way edge is the source.
1. **An error edge from the hub back to one client** pulls that client out of its
   row under dagre and 11.16.1, and its label lands on the exchange's label
   (Opus run 2's report, confirmed). The counts stay at 0; only `labelOverlap`
   shows it, and neither the matrix nor `render_check.py` reports it.
1. A datastore in the hub's group is not itself a problem.

**Documentation gaps confirmed** (18 of 31 reported):

- Recording a local-only run at a new revision hid the real GitHub and VS Code
  columns from the matrix's Current table; all six runs reported it.
  Fixed: `gen.py` carries a renderer's column forward from the newest revision
  of the same major version that measured it.
- The README's known results were incomplete, and it said to look at the dark
  screenshots only. Fixed, with a note on `labelOverlap`.
- A link to the r2.0.0 standard was broken by the rename. Fixed.
- Not yet fixed: how to show which side starts a two-way exchange (MMD-REL-02
  gives `-.->` for initiation, but the tests use `<-->` with the initiator in
  the label); how to draw an error reply to one of several clients; where a
  new test's meaning is checked when no answer key exists.

Not confirmed: a contradiction on the legend at three classes (both texts say
no legend at three or fewer); the datastore as the cause of the dagre problem
(lesson 3); duplicate "1." list numbers (Markdown numbering).

**Also changed:** `score.py` now finds a `sed -i` edit whose expression uses `|`
as its delimiter (Sonnet run 2's edit was missed); all twelve B1 scores are
unchanged. The suite was recorded as r2.1.0; the tests did not change.

**Leads to:** a proposed MMD-LAYOUT-07 clarification (write a two-way exchange
from its initiator) and a way to show an error reply to one client, each to be
tested before the standard changes.

## 2026-12-04: r2.1.0 and r1.1.5: MMD-LAYOUT-12 for hubs under dagre

From the next entry's evidence. The rationale guide (r1.1.5) adds the section
"Hubs under dagre: outcomes on edges", and the standard (r2.1.0) adds
**MMD-LAYOUT-12** (SHOULD, check: render): when one node exchanges with three or
more nodes in another group, draw the replies and failures that end a path as
edges, not nodes, so the render check's dagre copy has no edges through nodes.
MMD-VER-02 now says the dagre copy is judged by MMD-LAYOUT-12. The flowchart
template's checks, the skill's render step, and the root `CLAUDE.md` name the
rule. The r1.1.4 guide and r2.0.0 standard are in `mermaid/99_Archive/`.

Earlier entries keep the revision they tested. Runs recorded from here on use
`--rev r2.1.0`; the tests did not change, so the r2.0.0 numbers stand for them.

## 2026-12-04: hubs under the dagre fallback: outcomes as edges, not nodes

Settles whether a flowchart that is clean under ELK can be kept clean under the
dagre fallback (the gap three agent tests reported). Two matched pairs, each
differing only in how the failure path is drawn:

- [tests/10-home-lab-monitoring.md](tests/10-home-lab-monitoring.md), new: a
  second hub of another subject. Prometheus has a two-way exchange with each of
  three scraped hosts; the failure path (a scrape timeout, then Grafana's alert)
  is drawn as edges.
- [tests/variants/09b-dns-outcome-nodes.md](tests/variants/09b-dns-outcome-nodes.md)
  and
  [tests/variants/10b-monitoring-outcome-nodes.md](tests/variants/10b-monitoring-outcome-nodes.md):
  09 and 10 with the failure path drawn as outcome nodes in the hub's group.

| Diagram | Failure path | 12.3.0 as written | 12.2.0 ELK | 12.2.0 dagre | 11.16.1 without ELK |
| -- | -- | -- | -- | -- | -- |
| 09 DNS | Edges | Clean | Clean | Clean | Clean |
| 09b DNS | Nodes | Clean | Clean | 1 crossing, 2 through nodes | 1 crossing |
| 10 monitoring | Edges | Clean | Clean | Clean | Clean |
| 10b monitoring | Nodes | Clean | Clean | 1 crossing, 2 through nodes | 1 crossing, 1 through a node |

**Why:** the dagre screenshots show the mechanism. Dagre ranks the outcome
nodes between the hub and the group it talks to, so it places that group beside
the hub's group instead of below it, in a row. The hub's edges then run
sideways, and each one to a farther node passes through the nearer ones. With
the outcomes on edges, the group sits below the hub and every edge drops
straight to its node. ELK places both forms cleanly.

**With the model comparison:** every hub drawn with outcome nodes, ten in all
(the eight agent diagrams and 09b and 10b), had edges through nodes under
dagre. Every hub drawn with outcomes on edges, three in all (both Opus B1-p2
runs, one of them now test 09, and test 10), was clean on all four renderers.

**Not measured:** real GitHub, the VS Code preview, and the SharePoint web
parts (Mermaid 11.12 and 11.15 without ELK); the 11.16.1 run stands in for them.
The ELK screenshot of 10 and the dagre screenshots of 09b and 10b were looked at
on white and on the dark page.

**Leads to:** a rule for flowcharts in the next standard revision. A hub's
outcomes go on edges, and the render check's dagre copy is expected to show no
edges through nodes.

## 2026-12-04: test 09, home-lab DNS resolution, added

[tests/09-home-lab-dns-resolution.md](tests/09-home-lab-dns-resolution.md) is
the diagram Opus drew in the B1-p2 model comparison (run 2), with a new opening
line. It is the first test of a hub, one recursive resolver with a two-way
exchange to each of three public servers, under the dagre fallback.

| Renderer | Crossings | Through nodes | Through titles |
| -- | -: | -: | -: |
| 12.3.0 as written | 0 | 0 | 0 |
| 12.2.0, ELK | 0 | 0 | 0 |
| 12.2.0, dagre | 0 | 0 | 0 |
| 11.16.1 without ELK | 0 | 0 | 0 |

The render check was clean as written and in its dagre copy. The light and dark
screenshots show every node on the white card and in its group. Under dagre and
Mermaid 11 the legend moves below the diagram, leaving empty card space; under
ELK the public servers read authoritative, root, TLD from left to right, so the
step numbers carry the order. Meaning checked against
[models/keys/B1.md](models/keys/B1.md): every item met.

**What it shows for a dagre rule:** the hub itself is not the problem. In the
model comparison, the same hub with the blocked reply or SERVFAIL drawn as nodes
put edges through nodes under dagre in all eight runs that drew one; drawn as
edges, as here, it was clean on all four renderers. One diagram is not yet a
rule: a second hub test, of another subject, should show the same before the
standard says so. Real GitHub and the VS Code preview were not measured.

## 2026-12-04: model comparison, prompt B1-p2 (a checklist) on r2.0.0

The same six runs as the next entry, on the same docs commit (`c78319a`), with
one change: prompt [models/prompts/B1-p2.md](models/prompts/B1-p2.md) adds a
checklist the agent copies into its report and ticks only for what it verified,
saying how. The checklist states the answer key as requirements, names the
prompt as the source of truth for meaning, and lists the checks to pass. The
question was whether the first round's meaning errors came from the models or
from the instructions.

| Model | Time (two runs) | Meaning (key items missed) | Unearned ticks | dagre or Mermaid 11 |
| -- | -- | -- | -- | -- |
| Haiku | 3:54, 3:10 | None, None | 0, 0 | Edges through nodes in both |
| Sonnet | 2:17, 2:28 | None, None | 1, 1 | Crossings or edges through nodes in both |
| Opus | 3:35, 2:43 | None, None | 0, 0 | Clean in both |

**Every meaning error went away.** With B1-p1, five of six runs missed at least
one key item (Haiku's legend and bypassed resolver, Sonnet's root-to-TLD chain).
With B1-p2, none did. So those errors came from the instructions: the prompt
left the requirements unstated, and the documentation gave the agents nothing
to check meaning against (MMD-VER-05 names code, configuration, or a system,
none of which a new diagram has). What stays a model difference is what each
model supplies when the request is silent.

**The checklist cost time, mostly for Sonnet.** Both Sonnet runs took about a
minute longer than with B1-p1. Haiku and Opus each took about a minute longer in
one run and about the same in the other. Sonnet was still the fastest.

**Ticks were mostly honest.** Both Haiku runs left "the render check passes,
and every problem it reported was fixed" unticked, because the dagre copy still
had edges through nodes. Both Sonnet runs ticked it with the same problem
unfixed (each explained that the standard does not judge dagre). The Opus runs
had nothing unfixed. No run ticked a content item its diagram does not show.

**The dagre result now depends on outcome nodes, not on the model.** Every run
drew the correct shape, one resolver with an exchange to each public server.
The four that also drew the blocked reply or SERVFAIL as nodes in the home-lab
group put edges through nodes under dagre. Both Opus runs carried those outcomes
on edges instead, leaving three nodes in the group, and were clean on all four
renderers. That is the fix test 09 needed before a dagre rule for flowcharts can
be written.

**Documentation gaps, checked:** the dagre gap again (five runs; the skill's
"fix CHECK on the as-written render" leaves a dagre CHECK unclear); no format
for a findings entry, and no description of a test's `#` title; the flowchart
template has no class for an outcome such as a failure; and the matrix's
"Recording a new run" command includes `templates/*.md` while the README's does
not, so a README run never re-measures the templates.

**Limits:** two runs per model, started in parallel; one reviewer's reading of
the key and of each tick.

## 2026-12-04: model comparison, prompt B1-p1 on r2.0.0

The first runs in the matrix's "Model runs" table: Haiku 5.5, Sonnet 5.5, and
Opus 5.5, two runs each, run in parallel. Every agent got the same prompt,
[models/prompts/B1-p1.md](models/prompts/B1-p1.md) (the second and third Haiku
tests' wording), and a clean copy of commit `c78319a`. `models/score.py`
measured each run from its transcript and re-rendered its diagram; the diagrams
were scored against [models/keys/B1.md](models/keys/B1.md) by hand.

| Model | Time (two runs) | Workflow | Meaning (key items missed) | dagre or Mermaid 11 |
| -- | -- | -- | -- | -- |
| Haiku | 2:42, 3:18 | Every step, both runs | K7; K4, K5, K7 | Edges through nodes in both |
| Sonnet | 1:28, 1:27 | One run skipped the render check and the standard | K3, K5; K3 | Clean in both |
| Opus | 2:35, 2:40 | Every step, both runs | None | Edges through nodes in both |

**Time:** Sonnet took half as long as the others and used the fewest tokens.
Haiku was the slowest and used the most: it read more and ran more commands.

**Every model followed the workflow.** All six read the documents in nearly the
same order, linted, ran the harness, recorded, regenerated the matrix, and wrote
a findings entry; five ran the render check, and every run opened at least one
dark screenshot. Four of the six fixed a title hit after the render check
reported it, by MMD-LAYOUT-09.

**Meaning separates the models, and each made its own kind of mistake.**

- Haiku reused a class for a node of another role, so the legend misnames it
  (K7), as in the third Haiku test. One run also had the authoritative server
  reply to Pi-hole directly, bypassing Unbound.
- Sonnet drew root, TLD, and authoritative as a chain (root to TLD to
  authoritative), so the root appears to query the TLD (K3).
- Opus drew Unbound with a two-way edge to each public server, matching the key
  in both runs.

**The dagre result follows the shape, not the model.** Both Sonnet diagrams are
clean under dagre because a chain is easy to lay out. The correct shape, one
resolver talking to three servers, put edges through nodes under dagre in all
four Haiku and Opus runs. So a dagre rule for flowcharts would ask authors to
fix the accurate drawing, not the wrong one: test 09 must show a fix for that
shape before such a rule is written.

**Documentation gaps reported by more than one run**, checked:

1. **No format for a findings entry** (four runs). Confirmed.
1. **No rule for a flowchart clean under ELK but not under dagre** (three runs).
   Confirmed; the open question above.
1. **"Known results" in `README.md` lists only some of the expected non-zero
   counts**: test 01's dagre and 11.16.1 crossings and test 03's dagre problems
   are missing (two runs). Confirmed.
1. **The FINDINGS introduction says each section ends with a command that shows
   its original write-up**, which only the entries from the old evaluation
   folders can do (two runs). Confirmed.
1. **A new test's heading is not described**: tests open with a `#` title, then
   the line the README describes (two runs). Confirmed.
1. **The test number 09 named in earlier findings entries** still confused three
   runs, although each chose 09 correctly. Not a gap: the README rule is clear.

Single-run reports confirmed: the label-overlap count is computed but not
recorded or documented (it hid two label overlaps on 11.16.1 in one Haiku run);
the flowchart template has no decision or outcome classes, so agents borrow them
from test 08; `record.py` records the whole suite again, not only the new test;
and the README's "Add a test" steps do not mention `render_check.py`.

**Limits:** two runs per model; a parallel start, so the times include shared
load; "Tokens in" counts every request's whole context, cached or not. The
meaning scores are one reviewer's reading of the key.

## 2026-12-04: third Haiku agent test, after the second round of fixes

The same test again, on commit `932a55e` (the Python interpreter named in every
render command, the legend placed inside the card in MMD-STY-06, the first
entry's test marked as not kept), with a new Claude Haiku 5.5 subagent, a fresh
clone, and the second run's prompt unchanged.

**It completed the whole workflow again, and used the render check to fix a
layout problem.** It read the same documents in the same order. Its first
render failed `render_check.py` with an edge through the "Public DNS hierarchy"
title; it applied the standard's fix (MMD-LAYOUT-09: an untitled group, with the
group's name moved into the node labels), re-rendered clean, then ran the
harness on the whole suite offline, recorded 36 rows, regenerated the matrix,
ran the link checks, and wrote a findings entry. It used `~/.venv/bin/python`
from the start, as the fixed commands now say.

Its test, checked against its clone:

| Renderer | Crossings | Through nodes | Through titles |
| -- | -: | -: | -: |
| 12.3.0 as written | 0 | 0 | 0 |
| 12.2.0, ELK | 0 | 0 | 0 |
| 12.2.0, dagre | 0 | 2 | 0 |
| 11.16.1 without ELK | 0 | 1 | 0 |

The dark 11.16.1 screenshot confirms the edge through a node: "iterate: A
record" runs from the authoritative server into the TLD servers' box. The agent
opened three screenshots (its transcript, read later, shows which): the render
check's light one, the ELK dark one, and the 11.16.1 light one, which shows the
edge through the TLD box. It did not report that edge.

**What no tool caught:** the authoritative server uses the "Recursive resolver"
class, so it has Unbound's color and the legend names it wrongly. Lint and the
layout counts cannot see meaning; MMD-VER-05 (check meaning against the source
of truth) is a review step, and the agent did not do it.

**Documentation gaps it reported**, checked:

1. **A test number named but never kept.** `eval/README.md` says to use the next
   two-digit prefix, and the earlier entries name a test 09 that was never
   committed. The agent used 09, which is right; the README could say that only
   files in `tests/` count. Confirmed, minor.
1. **`eval/README.md` lists the tests as `01`–`08`**, which goes stale when a test
   is added (the agent updated it). Confirmed, minor.
1. **No rule for a flowchart that is clean under ELK but not under the dagre
   fallback.** MMD-LAYOUT-01 and MMD-VER-02 judge the declared engine (ELK);
   `render_check.py` reports the dagre copy but never fails on it; only state
   diagrams get a fallback rule (MMD-LAYOUT-04). This is the intended trade-off
   from the r1.1.4 decision, but no rule says so for flowcharts. Confirmed.
1. **`render_check.py` counts problems without naming the edge**, so finding it
   needs the screenshot. Confirmed; a usability gap.
1. **MMD-VER-08 (lint) comes before MMD-VER-01 in the standard.** Confirmed; it
   follows the workflow order (lint, then render), so likely deliberate.
1. **"The root `CLAUDE.md` copies disagree."** Not confirmed: the repository's
   `CLAUDE.md` and commit `932a55e` both give `~/.venv/bin/python`. The agent
   was most likely shown a copy of `CLAUDE.md` loaded before that commit.

**Verdict:** the workflow is now reliable for a Haiku-class agent. Three runs in
a row found it, and the last two completed it; the third needed no recovery from
a wrong command and fixed a layout problem by the rules. What it still misses is
judgment the tools cannot supply: acting on what a screenshot shows and checking
the diagram's meaning. Its test was not added to the suite; it stays in the
throwaway clone.

## 2026-12-04: second Haiku agent test, after the fixes

The same test as the next entry, repeated after commits `bbeb719` to `bbe0ca3`
(the "Add a test" fixes, offline renders from pinned Mermaid copies, the
toolchain guide). A new Claude Haiku 5.5 subagent, a fresh clone, and the same
task: add a home-lab DNS flowchart test, following the repository's documentation
from the root `CLAUDE.md`. One change to the prompt: it said plainly that only
publishing diagrams (gists, online editors) was off limits, and that running the
repository's own tools was fine. The first agent had read "no external websites"
as forbidding the harness.

**It completed the whole workflow.** It found it by the same route as the first
agent (`CLAUDE.md` → `mermaid/README.md` → `eval/README.md` → the standard, the
skill, the flowchart template), then:

- wrote `tests/09-home-lab-dns-resolution.md` from the template, linting clean;
- ran the harness on the whole suite, offline, with the pinned copies;
- looked at the dark screenshots, saw its legend sitting off the white card, and
  moved it inside;
- recorded the run (36 rows: tests 01–09 on four renderers), regenerated and
  formatted the matrix, and wrote a `FINDINGS.md` entry with the open problem.

Its test measured clean under ELK, dagre, and 12.3.0 as written (0 crossings, 0
edges through nodes, 0 through titles). On Mermaid 11.16.1 without ELK the
harness counted **1 label overlap**: "A record" and "no reply: timeout" stack
against each other where both edges leave the authoritative server. The
screenshot confirms it. The agent reported it rather than hiding it, and left it
unfixed. Every number above was re-checked against its clone.

**Documentation gaps it reported**, checked:

1. **No rule covers overlapping labels.** MMD-VER-02 requires 0 crossings and 0
   edges through nodes or titles; the harness also counts label and node
   overlaps, and the matrix records them, but no rule says what to do with one.
   Confirmed.
1. **Which Python runs the Playwright tools.** MMD-VER-01, the
   `mermaid-diagram` skill, `tools/README.md`, and the root `CLAUDE.md` show
   `python3 mermaid/tools/render_check.py`. Where the system Python lacks
   Playwright (as here), that prints an install hint and exits 2; the agent
   recovered by using `~/.venv/bin/python`. Confirmed; the four now use
   `~/.venv/bin/python`, and the script's error names the interpreter it ran
   under.
1. **The first agent's test is named but not kept.** The entry below names
   `tests/09-home-lab-dns-resolution.md`, which was never committed, and this run
   reused the number. The entry does say the file stayed in the throwaway
   clone, so this is partly a misreading. Confirmed as confusing; the entry now
   says "not kept" where it names the file.
1. **The legend's place on the card.** MMD-STY-05 says to use the card and
   MMD-STY-06 to build an `SG_LEGEND`, but only the flowchart template's notes
   say the legend goes inside `SG_CARD`. The agent caught it only in the dark
   screenshot. Confirmed; MMD-STY-06 now says so (a clarification of MMD-STY-05,
   so no version bump).

**Verdict:** the fixes worked. The first agent stopped at linting and missed a
title hit; this one ran every local step, read the counts, used the screenshots
to catch a mistake, and recorded honestly. What remains is in the rules and
commands, not the layout: an overlap rule, the Python interpreter, and the
legend. Its test was not added to the suite; it stays in the throwaway clone.

## 2026-12-04: a Haiku agent adds a test from the documentation alone

This tested whether the `eval/` layout and its documentation are enough for a
lower-tier model to add a test with no other help. A Claude Haiku 5.5 subagent
worked in a throwaway clone of the repository (no remote; the local
`node_modules` linked in). Its only instructions were the task: add a flowchart
test of home-lab DNS resolution (client, Pi-hole, Unbound, root, TLD, and
authoritative servers, with a failure path), following the repository's own
documentation from the root `CLAUDE.md`, without committing, pushing, using
GitHub, or pasting into websites. The prompt did not name `eval/`, the README,
the templates, or any command.

**What it got right:**

- **It found the workflow:** root `CLAUDE.md` → `mermaid/README.md` →
  `eval/README.md` → the standard, the `mermaid-diagram` skill, and the flowchart
  template, then an existing test as an example.
- **The test file followed the layout:** a test 09 (`09-home-lab-dns-resolution.md`,
  not kept, so the number is still free), the next two-digit prefix, started from the flowchart template, with a first
  line saying what it tests and which rules it exercises (every cited rule ID
  exists). It used ELK, the white card, groups, a legend, and distinct labels, and
  it linted clean on the first try. `test_lint.py` and `gen.py` ran as
  documented.

**What it missed:**

- **It skipped the render and record steps.** It read "no external websites" as
  covering `evaluate.py`'s download of Mermaid 12.3.0 and 11.16.1 from jsDelivr.
  The prompt's wording caused that, not the documentation: `eval/README.md`
  lists jsDelivr access as a requirement. With the steps skipped, it wrote no
  `FINDINGS.md` entry and recorded nothing, which the README's "Add a test" steps
  require.
- **Its own check missed a layout problem.** It wrote a local render script and
  looked at the light screenshot only, and reported the layout clean. Running the
  documented harness on its file afterwards gave 0 crossings and 0 edges through
  nodes in all four renders, but **1 edge through a title in every one**: "3 who
  serves com?" enters the "Public DNS hierarchy" group through its title
  (MMD-LAYOUT-09). The harness counts that; a quick look at a light screenshot did
  not catch it.

**Documentation gaps it reported**, checked:

- `eval/README.md`, "Add a test", says nothing about a test that cannot be run
  (for example, with no network): confirmed, minor.
- `eval/matrix/record.py`'s usage line still shows `--rev r1.1.3`: confirmed,
  stale example.
- The `mermaid-diagram` skill and `tools/README.md` use `--out /tmp/mermaid-check`
  for the render check: confirmed. That suits the repository, but sessions with a
  scratchpad rule will hesitate over it.
- "No local-only render path": the harness has no switch to skip the jsDelivr
  renderers. Confirmed, but by design; the README states the requirement.

The first three were fixed the same day: "Add a test" now says what to do when
the suite cannot run and to read the counts, not only the screenshots;
`record.py` shows `--rev r2.0.0`; the skill and the tools README take any
scratch folder for `--out`.

**Verdict:** the layout works. A Haiku-class agent found the suite, named and
placed the test correctly, and followed the standard without help. The weak
point is the step that needs judgment: running the harness and reading its
counts rather than trusting a screenshot. The test file was not added to the
suite; it stays in the throwaway clone.

## 2026-12-04: test suite consolidated into `eval/`

The four evaluation folders and the test matrix moved here. The suite is now
one set of tests, kept current with the standard:

- `tests/01`–`08` are the r1.1.4 tests brought up to standard r2.0.0. 01, 02,
  and variant 02b got distinct labels on neighboring edges (MMD-REL-07). 03, 04,
  05, 06, and variant 03g got the white card (MMD-STY-05). 05 and 06 got the full
  theme-variable set (MMD-FM-04). 04's self-message on the rightmost participant
  was shortened to "Verify certificate", as in the sequence template. 03g got
  the `layout: dagre` reason comment (MMD-LAYOUT-03).
- Kept variants: `03g-state-split-dagre` (cited by MMD-LAYOUT-04) and
  `02b-title-nbsp` (cited by MMD-LAYOUT-09). The r1.1.3 open items and the
  r2.0.0 `bg/` variants were dropped; their winning forms are in the templates.

The run recorded as r2.0.0 in the matrix (local Mermaid 12.2.0 with ELK and with
dagre, 12.3.0 from jsDelivr as written, 11.16.1 with no ELK) gave:

- **12.3.0 as written (the GitHub approximation): every test clean** except
  03g's two crossings, which are `crash` and `exit before ready` meeting at
  their shared end, as before.
- **Mermaid 11.16.1 without ELK:** 03 fails (`Unknown layout algorithm: elk`) and
  05 fails (the ER card needs 11.17.0), as the standard says. 01 keeps its one
  dagre crossing.
- **The cards did not move any edge onto a node or a title.** The dark-page
  screenshots of 01, 03, 04, and 06 were checked: each sits on its white card.
- The harness counted 20 label overlaps on 03 (8 in the r1.1.2 run, before the card). The screenshot
  shows its transition labels clear of each other; the count includes labels
  touching the card's and the composite's borders.

Not verified: real GitHub and the VS Code preview were not re-measured for the
tests. The templates, which carry the same cards, were measured on both on
2026-12-04 (next section).

## 2026-12-04: r2.0.0 templates and white cards

This tested the five templates in `../templates/` that
`mermaid-standard-r2.0.0` (now archived; see the current [standard](../mermaid-standard-r2.5.1.md)) tells agents to start
from, plus one variant:

- `flowchart`: the r1.1.4 starter template.
- `state`, `class`, `er`, `sequence`: built from the r1.1.4 test diagrams 03, 06,
  05, and 04, with numbered section comments. The class template adds the full
  light theme-variable set.
- `02b-title-nbsp-elk.md` (now `tests/variants/02b-title-nbsp.md`): the r1.1.3
  pipeline with one-sided `#nbsp;` title padding, under ELK, to check
  MMD-LAYOUT-09's padding fix in VS Code.

### Method (r2.0.0)

- **Harness:** `../tools/eval/evaluate.py` with local Mermaid 12.2.0 forced to
  ELK and to dagre, and Mermaid 12.3.0 and 11.16.1 (no ELK) from jsDelivr, as
  written. Results in `renders/metrics.jsonl`.
- **GitHub:** a secret gist holding only these diagrams and an `info` block,
  measured with `../tools/eval/github/run_gist.py` and then deleted. Results in
  `renders/github/`.
- **VS Code:** the Markdown preview of VS Code 1.149.0 (Mermaid 12.2.0), driven by
  `../tools/eval/vscode/preview.py` on `vscode-check.md` (the five templates and
  02b, each as written and forced to dagre), measured by `measure.py`. Results
  and screenshots in `renders/vscode/`.

### Results (r2.0.0)

| Template | GitHub 12.3.0 | VS Code 1.149.0 | Local ELK 12.2.0 | dagre copy | Mermaid 11, no ELK |
| -- | -- | -- | -- | -- | -- |
| flowchart | clean | clean | clean | clean | clean (dagre) |
| state | clean | clean | clean | 1 crossing, 1 through node | fails: `Unknown layout algorithm: elk` |
| class | clean | clean | clean | clean | clean (dagre) |
| er | clean | clean | clean | clean | fails: needs 11.17.0 for the card |
| sequence | clean | clean | clean | clean | clean |
| 02b `#nbsp;` padding | clean | clean | clean | clean | clean (dagre) |

"Clean" means 0 crossings, 0 edges through nodes, and 0 edges through titles.

### White cards for every type

The first templates gave only the flowchart a white card; the user's VS Code
screenshots showed the state, class, ER, and sequence templates drawn straight
on the dark editor page. Two approaches were tested.

**A `themeCSS` rule for the canvas: does not work.** The root `<svg>` has no
background, and Mermaid prefixes every `themeCSS` selector with the diagram's ID
as a descendant, so `&` becomes `#id #id`. Eight selectors (`&`, `& `,
`&:not(#x)`, `:scope`, `svg`, `&.statediagram`, `[aria-roledescription]`,
`&[aria-roledescription]`) left the computed background transparent in Mermaid
12.2.0, 12.3.0, and 11.17.2.

**A white shape inside each diagram: works.** The variants in `variants/bg/`
(results in `renders/bg/` and `renders/bg-github/`) were then folded into the
templates and re-measured above:

| Type | Card | Result |
| -- | -- | -- |
| state | wrapper composite `state " " as SG_CARD` | White on GitHub and in VS Code; a thin border shows; layout clean under ELK |
| class | `namespace SG_CARD`, filled white and untitled through `themeCSS` | White, no title; renders on Mermaid 11.16.1 too |
| ER | `subgraph SG_CARD[" "]` | White; fails on Mermaid 11.16.1, so it needs 11.17.0 or later |
| sequence | `box rgb(255,255,255)` around all participants | White, except a dark notch where a long self-message on the rightmost participant stretched the frames past the box; shortening that label to "Verify certificate" removed it |

### Findings (r2.0.0)

1. **Every template is clean on GitHub and in VS Code**, the two hosts the
   standard targets, and now sits on a white card in both.
1. **`#nbsp;` title padding works in VS Code 1.149.0.** The padded titles moved
   left of their entering edges, with no literal `&nbsp;` text, as on GitHub.
   MMD-LAYOUT-09 now lists both hosts.
1. **The state template behaves as the standard says.** It fails on Mermaid 11
   without ELK and draws a transition through its composite under dagre; the
   template's "must render on Mermaid 11 without ELK" section gives the
   alternative (MMD-LAYOUT-04).
1. **The class template's light set reads on dark pages.** In the VS Code
   screenshot on the dark editor background, class boxes, relationship labels,
   and cardinalities all had light backing.

Not verified: GitHub repository pages (the gist uses the same renderer) and
GitLab; Firefox and Safari. The counts are heuristics; the flagged dagre result
was confirmed in r1.1.4.

Original write-up: `git show 7058d88:mermaid/eval-r2.0.0/EVALUATION.md`.

## 2026-12-04: r1.1.4, ELK default, VS Code, state diagrams without ELK

This tested mermaid-best-practices r1.1.4, which made `layout: elk` the default
after the r1.1.3 evaluation (below) measured both engines on real GitHub. The
eight test files were the r1.1.3 tests rewritten to r1.1.4:

- `layout: elk` in every file except the sequence diagram, which has no layout
  engine.
- 02: the Build and Deploy groups untitled (r1.1.3 variant 02d), the portable fix
  for edges through a title.
- 03: the Running composite kept, since ELK routed around it on GitHub.
- 07: Monitoring inside the on-site group (r1.1.3 variant 07a), and the on-site
  and off-site groups untitled; the PBS node labels name each site.

`03g-state-split-dagre.md` (now in `tests/variants/`) was the r1.1.3 split state
diagram, unchanged (`layout: dagre`), kept as the alternative to 03 for hosts
without ELK.

### Method (r1.1.4)

- **Harness.** `../tools/eval/evaluate.py` renders every block with the local
  Mermaid 12.2.0 forced to ELK and to dagre, and as written with two copies from
  jsDelivr: 12.3.0 (the GitHub approximation, since GitHub reported 12.3.0) and
  11.16.1 with no ELK loader (a host that falls back to dagre). Results in
  `renders/metrics.jsonl` and `renders/open-items/metrics.jsonl`.
- **Real GitHub.** `../tools/eval/github/run_gist.py` measured a secret gist
  holding only the test diagrams, 03g, and the guide's six blocks, then the gist
  was deleted. Results in `renders/github/`.
- **Online editors.** `../tools/eval/sites/run.py` pasted the same diagrams
  (without 03g) into mermaidviewer.com (12.3.0) and mermaid-drawing.com (11.17.2).
  A marker comment was watched for in outgoing requests; none carried it.
  Results in `renders/sites/`.
- **Render-check page.** The r1.1.4 page was extracted from the guide and run on
  the guide in default mode, `?github=1`, and `?v=11.16.1&noelk=1`, each with "as
  written + elk + dagre": 18 of 18 renders clean in each mode.

### Results on real GitHub (r1.1.4, Mermaid 12.3.0)

| File | Size | Crossings | Through nodes | Through titles | r1.1.3 on GitHub |
| -- | -- | -: | -: | -: | -- |
| 01 three-site network | 1132×1531 | 0 | 0 | 0 | 1 crossing |
| 02 pipeline, untitled groups | 816×1743 | 0 | 0 | 0 | 1 title hit |
| 03 state lifecycle, composite kept | 1003×931 | 0 | 0 | 0 | 1 crossing, 1 through node |
| 04 sequence | 921×1107 | 0 | 0 | 0 | clean |
| 05 ER | 457×1147 | 0 | 0 | 0 | clean |
| 06 class | 578×814 | 0 | 0 | 0 | clean |
| 07 Proxmox backup | 911×1355 | 0 | 0 | 0 | 1 through node |
| 08 incident triage | 706×1632 | 0 | 0 | 0 | clean |
| Guide blocks 1–6 |  | 0 | 0 | 0 | clean |

Every r1.1.4 diagram measured clean on GitHub, the first revision to do so. The
screenshots were checked on GitHub's light and dark modes; 07's untitled groups
read clearly because the node labels carry the site names.

### Findings (r1.1.4)

1. **ELK plus the title fix gave clean drawings on every Mermaid 12 renderer:**
   GitHub, the 12.3.0 approximation, local 12.2.0, and mermaidviewer.com.

1. **A state diagram with `layout: elk` fails on Mermaid 11 without ELK.** Test 03
   showed "Syntax error in text" on mermaid-drawing.com (11.17.2), and the harness
   got `Unknown layout algorithm: elk` from 11.16.1. A minimal check with plain
   Mermaid from jsDelivr, front matter or init directive:

   | Mermaid | flowchart | state | class | ER |
   | -- | -- | -- | -- | -- |
   | 11.4.0, 11.10.0, 11.16.1, 11.17.2 | falls back to dagre | **fails** | falls back | falls back |
   | 12.3.0 | ELK | ELK | ELK | ELK |

   The guide had said a host without ELK falls back to dagre silently; that is
   true for flowchart, class, and ER diagrams only. The guide now says so; see
   the decision below.

1. **The dagre fallback stays readable for the other types.** On 11.16.1 without
   ELK, the r1.1.4 flowcharts drew as dagre: 01 kept its one crossing, and 02 and
   07 were clean. The guide's own blocks were clean.

1. **The dagre alternative for 03 renders everywhere.** 03g (`layout: dagre`,
   Running split out) rendered on 12.3.0, 12.2.0, and 11.16.1 with no edge
   through a node. Its two counted crossings are `crash` and `exit before ready`
   meeting at their shared end, as in r1.1.3.

1. **mermaidviewer.com now draws into a fixed canvas.** Its reported size was
   1784×1184 for every diagram, so its sizes are not comparable; the counts,
   measured on the drawing's own geometry, are.

### VS Code preview

VS Code's built-in preview was checked in two ways:

- **Bundled versions.** The `mermaid-markdown-features` extension asks for
  Mermaid `^11.15.0` in 1.121 to 1.135, `^11.16.1` in 1.140 to 1.145 (each with
  `@mermaid-js/layout-elk`, registered in the 1.145.0 source), and `^12.2.0` in
  1.147 to 1.149. The 1.149.0 build (Dec. 2, 2026) contains Mermaid 12.2.0 and its
  ELK chunk. The preview initializes Mermaid with `layout: "dagre"` per diagram
  type; with that initialization and Mermaid 12.2.0 in a browser, front-matter
  `layout: elk` still gave ELK drawings.
- **The real preview.** `../tools/eval/vscode/preview.py` opened
  `../tools/eval/vscode/check.md` (an `info` block, then 01, 03, 05, 06, and 07 as
  written and forced to dagre) in the installed VS Code under Xvfb with a
  throwaway profile, opened the Markdown preview, and saved each SVG;
  `../tools/eval/vscode/measure.py` measured them. It was run on 1.144.0 and,
  after an upgrade the same day, on 1.149.0 (`renders/vscode/`).

| Test | 1.149.0, `layout: elk` | 1.144.0, `layout: elk` | dagre copy (both) |
| -- | -- | -- | -- |
| `info` | Mermaid 12.2.0 | Mermaid 11.17.2 |  |
| 01 network | 1042×1355, clean | 787×1108, clean | 1 crossing |
| 03 state | 915×862, clean | 464×907, clean | 1 crossing, 1 through node |
| 05 ER | clean | clean | clean |
| 06 class | clean | clean | clean |
| 07 backup | clean | clean | clean |

In 1.149.0 the ELK state diagram matched Mermaid 12's ELK drawing on GitHub: top
to bottom, regions side by side. In 1.144.0, Mermaid 11 with the ELK add-on drew
it bottom to top with the regions stacked; still clean, but a different shape.

### Decision: state diagrams keep ELK

The two main hosts, GitHub (12.3.0) and VS Code's preview, both drew the ELK
state diagram cleanly. r1.1.4 therefore keeps `layout: elk` for state diagrams
and warns that they fail on Mermaid 11 hosts without ELK, such as
mermaid-drawing.com, pointing to `layout: dagre` with the split composite (03g)
for diagrams that must render there. This is MMD-LAYOUT-04 in the standard.

Not verified: GitHub repository pages (the gist uses the same renderer) and
GitLab; VS Code releases other than 1.144.0 and 1.149.0, and the pre-1.121
`bierner.markdown-mermaid` extension; Firefox and Safari. The counts are
heuristics; every flagged case was confirmed in a screenshot.

Original write-up: `git show 7058d88:mermaid/eval-r1.1.4/EVALUATION.md`.

## 2026-12-04: r1.1.3, real GitHub, title fixes, online editors

Condensed. This tested mermaid-best-practices r1.1.3 (dated 2026-12-03, follow-ups
on 2026-12-04): `layout: dagre`, `flowchart TB`, edges written from inside a
group outward, distinct labels on neighboring edges, the ER `.labelBkg` rule, and
the full light theme set. Six tests were the r1.1.2 diagrams rewritten; 07
(Proxmox backup) and 08 (incident triage) were new. The guide's six blocks were
tested too.

**What was run:** the harness (Mermaid 12.2.0 with ELK and dagre, 11.16.1 with no
ELK as the GitHub approximation); the guide's render-check page driven headlessly
in default and `?github=1` modes (same counts as the harness); 22 open-item
variants of 02, 03, and 07; three public online editors; and three secret gists
on real GitHub, deleted afterwards.

**Results:**

- **The r1.1.3 rules worked.** Inside-out edges removed every title hit in 01;
  distinct IPsec labels stopped colliding; ER labels were opaque on dark pages;
  TB took the pipeline from 2618 px wide to 631.
- **Edges entering a group from above run through its centered title** (02: 1
  hit, 07: 2). Two fixes cleared it: one-sided `#nbsp;` title padding (02b) and
  untitled groups (02d). Raw U+00A0 padding is stripped, and `subGraphTitleMargin`
  only adds space. Padding works only when every entering edge comes from one
  side (07g, 07h failed). These became MMD-LAYOUT-09.
- **07: an ungrouped node was clipped** by the sync line under 12.x dagre. Putting
  Monitoring in the group that owns it (07a) fixed it; declaration order changed
  nothing. This became MMD-LAYOUT-08.
- **03: under dagre, `reset-failed` ran through the Running composite.** Six
  reorderings, `direction LR`, and dropping the parallel regions all failed.
  Splitting the composite into a simple state (03g, 605×486) fixed it, leaving
  two counted crossings at a shared end.
- **Online editors:** mermaidviewer.com (12.3.0) matched local 12.2.0 dagre.
  mermaid-drawing.com (11.17.2) showed `#nbsp;` padding as literal text, so the
  guide lists untitled groups first as the portable fix. mermaidpreview.com
  (10.9.6) could not parse edge IDs, which need Mermaid 11.5.0 or later, and was
  dropped.
- **Real GitHub runs Mermaid 12.3.0 and honors `layout: elk`.** A copy of 01 with
  `layout: elk` was drawn by ELK with 0 crossings. GitHub matched 12.x dagre, not
  the 11.16.1 approximation. Every fix (02b, 02d, 03g, 07a) held there.
- **Every diagram under `layout: elk` on GitHub:** 0 crossings and 0 edges through
  nodes everywhere, including 03 with its composite intact; the cost was edges
  through group titles (02: 2, 07: 4) and 1.1 to 2 times the edge length. Neither
  engine was clean on everything as written. This evidence led r1.1.4 to make ELK
  the default (MMD-LAYOUT-01).

Original write-up, with per-variant numbers:
`git show d460ab7:mermaid/eval-r1.1.3/EVALUATION.md`.

## 2026-12-03: r1.1.2, ELK and dagre compared

Condensed. This tested mermaid-best-practices r1.1.2 with ten diagrams (light
palette, full theme set, `SG_CARD` wrapper, stable IDs, named edge classes). The
harness rendered each with Mermaid 12.2.0 forced to ELK and to dagre, and with
11.16.1 with no ELK loader (GitHub reported 11.16.1 in Aug. 2026). It measured
edge crossings, edges through nodes, edges through titles, label overlaps, and
edge length, on white and on `#0d1117`.

**Results:**

- **Mermaid 11 silently ignored `layout: elk`:** 01 drew as dagre on 11.16.1, with
  no warning.
- **Edge direction mattered; declaration order did not.** Writing edges from inside
  a site toward the shared node cut title hits from 5 (ELK) or 3 (dagre) to 0 and
  dagre crossings from 3 to 1. Reordering declarations (01c, 02b) changed nothing.
  This became MMD-LAYOUT-07.
- **ELK gave fewer crossings** (0 on 01 and 03, against 1 under dagre) with longer,
  orthogonal routes, about 1.6 to 1.9 times the edge length.
- **The ER `subgraph` card failed on 11.16.1** ("svg element not in render tree"),
  confirming the 11.17.0 requirement (MMD-TYPE-01).
- **ER relationship labels were unreadable on dark pages.** The fix was
  `themeCSS: ".labelBkg, .edgeLabel { background-color: white; }"`;
  `edgeLabelBackground` does not reach them, and thickening `.relationshipLine`
  scaled the crow's feet over the labels.
- **Twin labels collide** where their edges cross; this became the distinct-label
  rule (MMD-REL-07).
- **State diagrams had no white card** at the time (fixed in r2.0.0 with a wrapper
  composite), and under dagre `reset-failed` ran through the Running composite.

These results led r1.1.3 to adopt dagre as the default (GitHub then appeared to
ignore ELK; reversed in r1.1.4), reorder the layout steps, and add the GitHub
mode and layout metrics to the render-check page.

Original write-up, with the full results table:
`git show 1e2fe3d:mermaid/eval-r1.1.2/EVALUATION.md`.
