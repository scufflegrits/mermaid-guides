# MLB Playoffs 2026: Structure, Rules and Bracket

*Last updated Tuesday, Oct. 20, 2026. Both pennants are decided: the Rays beat the Guardians 4-2 in the ALCS and the Brewers swept the Dodgers in the NLCS. The World Series, Rays vs. Brewers, opens Friday, Oct. 23, in Milwaukee.*

## How MLB is organized

Major League Baseball has 30 teams split into two leagues, the **American League (AL)** and the **National League (NL)**. Each league has three divisions (East, Central and West) of five teams each, and every team plays a 162-game regular season.

| League | East                                       | Central                                     | West                                         |
| ------ | ------------------------------------------ | ------------------------------------------- | -------------------------------------------- |
| **AL** | Orioles, Red Sox, Yankees, Rays, Blue Jays | White Sox, Guardians, Tigers, Royals, Twins | Athletics, Astros, Angels, Mariners, Rangers |
| **NL** | Braves, Marlins, Mets, Phillies, Nationals | Cubs, Reds, Brewers, Pirates, Cardinals     | D-backs, Rockies, Dodgers, Padres, Giants    |

## Making the playoffs

Each league sends six teams to the postseason, 12 in total.

**Division winners (seeds 1–3).** The team with the best record in each division wins it. The three division winners are seeded 1 through 3 by record.

**Wild cards (seeds 4–6).** The wild cards are the three teams with the best records among everyone else in the league, regardless of division. They are seeded 4 through 6 by record.

Division winners always outrank wild cards. A division winner with a worse record than a wild card still gets the higher seed. In 2026 the Astros won the AL West at 81-81 and were seeded third, ahead of the 93-68 Yankees.

**Tiebreakers.** Since 2022, ties in the standings are settled by formula, starting with head-to-head record, rather than by a one-game playoff.

## The rounds

1. **Wild Card Series (best of 3).** Seed 3 hosts seed 6, and seed 4 hosts seed 5. The higher seed hosts every game. Seeds 1 and 2 get a bye.
1. **Division Series (best of 5).** Seed 1 plays the 4/5 winner, and seed 2 plays the 3/6 winner. The bracket is fixed, so MLB does not reseed after the first round. The higher seed hosts Games 1, 2 and 5 (a 2-2-1 format).
1. **League Championship Series (best of 7).** The two Division Series winners in each league play for the pennant: the ALCS decides the AL champion and the NLCS decides the NL champion. The higher seed hosts Games 1, 2, 6 and 7 (a 2-3-2 format).
1. **World Series (best of 7).** The AL champion plays the NL champion. The team with the better regular-season record hosts Games 1, 2, 6 and 7, and seeds play no role here.

## Why it matters

Winning a division guarantees a playoff spot and a top-three seed. A first-round bye lets the top two seeds skip a short, high-variance series and rest their pitchers, which is a big advantage. The wild cards still have a real shot, though, since any team that qualifies can win it all.

## The bracket at a glance

This is the format for one league. The AL and NL each run an identical bracket, and their champions meet in the World Series.

```mermaid
---
# CONFIGURATION (YAML front matter)
# Pins this diagram's look so it renders the same in every
# viewer (GitHub light or dark mode, VS Code, mmdc) instead of
# inheriting the viewer's theme and layout engine. This block
# must be the diagram's very first line: a %% comment above
# the opening --- is a parse error. Mermaid versions older
# than 10.5 ignore it and fall back to their own defaults.
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Classic layout engine, the default in Mermaid, VS Code and
  # GitHub. ELK (the mmdc 12 default) ignores subgraph
  # "direction" and would stack the rounds top to bottom.
  layout: dagre
  # Canvas, lines, edge labels and subgraph boxes, in named CSS
  # colors. Node colors come from the classDef lines at the
  # bottom, not from these variables. Subgraph titles use dark
  # text, so the group classDefs fill containers white to keep
  # titles readable on a dark page.
  themeVariables:
    background: white
    primaryColor: white
    primaryTextColor: black
    primaryBorderColor: silver
    textColor: darkslategray
    titleColor: darkslategray
    lineColor: dimgray
    edgeLabelBackground: white
    clusterBkg: white
    clusterBorder: silver
  flowchart:
    # basis = gentle curves; step = right angles.
    curve: basis
    # Mermaid's default spacing, pinned.
    nodeSpacing: 50
    rankSpacing: 50
    # Needed for <b> and <br/> inside labels.
    htmlLabels: true
---
%% ============================================================
%% MLB PLAYOFF BRACKET, ONE LEAGUE (HIGH-LEVEL VIEW)
%% Six seeds enter; the AL and NL each run this bracket.
%% ============================================================
flowchart LR

  %% SG_BRACKET: invisible white wrapper around the whole
  %% bracket. Its label is a single space so no title shows.
  %% The white fill keeps the space between groups (and the
  %% gray connecting lines) readable on a dark page.
  subgraph SG_BRACKET[" "]
    direction LR

    %% Seeds: purple = division winners, teal = wild cards.
    %% Order is chosen so each seed sits next to its opponent.
    subgraph SG_SEEDS["Seeds"]
      SEED_01["Seed 1<br/>Division winner"]:::nodeDivisionWinner
      SEED_04["Seed 4<br/>Wild card"]:::nodeWildCard
      SEED_05["Seed 5<br/>Wild card"]:::nodeWildCard
      SEED_02["Seed 2<br/>Division winner"]:::nodeDivisionWinner
      SEED_03["Seed 3<br/>Division winner"]:::nodeDivisionWinner
      SEED_06["Seed 6<br/>Wild card"]:::nodeWildCard
    end

    %% Round 1: seeds 3-6 play; seeds 1 and 2 have a bye.
    subgraph SG_WILD_CARD_SERIES["Wild Card Series"]
      WILD_CARD_04_05["4 hosts 5<br/>Best of 3"]:::nodeWildCardSeries
      WILD_CARD_03_06["3 hosts 6<br/>Best of 3"]:::nodeWildCardSeries
    end

    %% Round 2: fixed bracket, no reseeding.
    subgraph SG_DIVISION_SERIES["Division Series"]
      DIVISION_SERIES_01["1 vs 4/5 winner<br/>Best of 5"]:::nodeDivisionSeries
      DIVISION_SERIES_02["2 vs 3/6 winner<br/>Best of 5"]:::nodeDivisionSeries
    end

    %% Round 3: the pennant.
    LEAGUE_CHAMPIONSHIP["League Championship<br/>Best of 7"]:::nodeLeagueChampionship

    %% Round 4: against the other league's champion.
    WORLD_SERIES["World Series<br/>Best of 7<br/>vs other league's champ"]:::nodeWorldSeries

    %% Seeds 1 and 2 skip straight to the Division Series.
    SEED_04 & SEED_05 --> WILD_CARD_04_05
    SEED_03 & SEED_06 --> WILD_CARD_03_06
    SEED_01 -- "bye" --> DIVISION_SERIES_01
    WILD_CARD_04_05 --> DIVISION_SERIES_01
    SEED_02 -- "bye" --> DIVISION_SERIES_02
    WILD_CARD_03_06 --> DIVISION_SERIES_02
    DIVISION_SERIES_01 & DIVISION_SERIES_02 --> LEAGUE_CHAMPIONSHIP
    LEAGUE_CHAMPIONSHIP --> WORLD_SERIES
  end

  %% Styles (named CSS colors, same palette as the full diagram).
  classDef nodeDivisionWinner fill:lavender,stroke:slateblue,stroke-width:0.5px,color:darkslateblue
  classDef nodeWildCard fill:honeydew,stroke:teal,stroke-width:0.5px,color:darkslategray
  classDef nodeWildCardSeries fill:lavenderblush,stroke:palevioletred,stroke-width:0.5px,color:mediumvioletred
  classDef nodeDivisionSeries fill:whitesmoke,stroke:dimgray,stroke-width:0.5px,color:black
  classDef nodeLeagueChampionship fill:aliceblue,stroke:steelblue,stroke-width:0.5px,color:midnightblue
  classDef nodeWorldSeries fill:cornsilk,stroke:darkgoldenrod,stroke-width:0.5px,color:saddlebrown
  classDef groupStage fill:white,stroke:silver,stroke-width:0.5px
  class SG_SEEDS,SG_WILD_CARD_SERIES,SG_DIVISION_SERIES groupStage
  %% Invisible SG_BRACKET wrapper: white fill, no border.
  classDef groupWrapper fill:white,stroke:none
  class SG_BRACKET groupWrapper
```

## The 2026 field

**American League.** The Rays (98-64) and Guardians (85-77) earned the byes as the top two seeds, and the Astros (81-81) took the third seed as AL West champions. The wild cards were the Yankees (93-68), Red Sox (87-75) and White Sox (84-78).

**National League.** The Brewers (103-59) and Dodgers (100-62) earned the byes, and the Braves (94-68) took the third seed as NL East champions. The wild cards were the Padres (91-71), Cubs (89-73) and Phillies (88-74). The D-backs (86-76) missed the last spot by two games.

**Wild Card Series results.** The Yankees swept the Red Sox, the White Sox swept the Astros and the Padres swept the Cubs, all 2-0. The Braves beat the Phillies 2-1 in the only series to need a third game.

**Division Series results.** The Rays swept the Yankees 3-0, and the Guardians came back from 0-2 to beat the White Sox 3-2. In the NL, the Brewers beat the Padres 3-1 and the Dodgers beat the Braves 3-1. That leaves the top two seeds in both leagues: Rays vs. Guardians in the ALCS and Brewers vs. Dodgers in the NLCS.

**League Championship Series.** The Brewers swept the Dodgers 4-0 to win the NL pennant, taking two games at home and two in Los Angeles. In the ALCS, the Guardians led the Rays 2-1 after a 3-2 win in Game 3, which was moved up to the afternoon because of a rain forecast. Tampa Bay then won three straight to take the series 4-2: 7-3 and 3-1 in Cleveland, then 7-3 at home in Game 6. Games 4 and 5 were played Saturday and Sunday instead of the originally scheduled Friday and Saturday.

**World Series: Rays vs. Brewers.** The matchup pits the AL's top seed (98-64) against the NL's top seed and MLB's best team (103-59). The Brewers have the better record, so they host Games 1, 2, 6 and 7; the Rays host Games 3, 4 and 5. Every game starts at 8 p.m. ET on FOX.

## Key dates

| Round            | Dates (2026)      |
| ---------------- | ----------------- |
| Wild Card Series | Sept. 29 – Oct. 1 |
| Division Series  | Oct. 3 – Oct. 10  |
| NLCS (final)     | Oct. 11 – Oct. 15 |
| ALCS (final)     | Oct. 12 – Oct. 19 |
| World Series     | Oct. 23 – Oct. 31 |

Games 4 and 5 of the Division Series, and Games 5 through 7 of the LCS and World Series, are played only if needed. A World Series Game 7 would fall on Halloween. All dates come from MLB's published schedule and are subject to change.

## Full 2026 bracket

This diagram follows each league from final standings through seeding and every round to the World Series. Each series box lists every game, played or scheduled.

**Reading the game lines:**

| Example                  | Meaning                                                      |
| ------------------------ | ------------------------------------------------------------ |
| `G1 · Sat 10/3 · TB 1-0` | Played: winner and score                                     |
| `G2 · Mon 10/5 · @TB`    | Upcoming: `@` marks the home team                            |
| `G4* · Thu 10/8 · @NYY`  | Played only if necessary                                     |
| `@Hi` / `@Lo`            | Higher / lower seed hosts (World Series: Hi = better record) |
| `@NL` / `@AL`            | NL / AL champion hosts (World Series) |

```mermaid
---
# CONFIGURATION (YAML front matter)
# Pins this diagram's look so it renders the same in every
# viewer (GitHub light or dark mode, VS Code, mmdc) instead of
# inheriting the viewer's theme and layout engine. This block
# must be the diagram's very first line: a %% comment above
# the opening --- is a parse error. Mermaid versions older
# than 10.5 ignore it and fall back to their own defaults.
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Classic layout engine, the default in Mermaid, VS Code and
  # GitHub. ELK (the mmdc 12 default) ignores subgraph
  # "direction" and would stack the bracket top to bottom.
  layout: dagre
  # Canvas, lines, edge labels and subgraph boxes, in named CSS
  # colors. Node colors come from the classDef lines at the
  # bottom, not from these variables. Subgraph titles use dark
  # text, so the group classDefs fill containers white to keep
  # titles readable on a dark page.
  themeVariables:
    background: white
    primaryColor: white
    primaryTextColor: black
    primaryBorderColor: silver
    textColor: darkslategray
    titleColor: darkslategray
    lineColor: dimgray
    edgeLabelBackground: white
    clusterBkg: white
    clusterBorder: silver
  flowchart:
    # basis = gentle curves; step = right angles.
    curve: basis
    # Mermaid's default spacing, pinned.
    nodeSpacing: 50
    rankSpacing: 50
    # Needed for <b> and <br/> inside labels.
    htmlLabels: true
    # Text wraps at 400px instead of about 200px, so each game
    # line stays on one row instead of turning series boxes
    # tall and narrow.
    wrappingWidth: 400
---
%% ============================================================
%% 2026 MLB POSTSEASON: FROM REGULAR SEASON TO WORLD SERIES
%% Populated with final 2026 regular-season records.
%% Updated Tuesday, Oct. 20, 2026: every round through the
%% LCS is final (TB 4-2, MIL 4-0). World Series: TB vs MIL.
%% Every remaining game is pre-filled from MLB's official
%% postseason schedule (dates are subject to change).
%% ------------------------------------------------------------
%% HOW TO UPDATE A GAME
%% Each game is one line inside its series node:
%%   Upcoming:      G2 · Mon 10/5 · @TB
%%   Played:        G2 · Mon 10/5 · TB 4-2
%%   If necessary:  G4* · Thu 10/8 · @NYY   (delete if unplayed)
%% "@XX" = home team. "@Hi" / "@Lo" = higher / lower seed
%% (World Series: Hi = better regular-season record).
%% After each game, also update the series status line
%% (e.g. "TB leads 2-0") and, when a series ends, replace the
%% matchup placeholder in the next round (e.g. "TB/NYY").
%% ============================================================


%% Outer layout runs top to bottom, stacking three blocks:
%% the bracket, the rules, then the legend.
flowchart TB

  %% ----------------------------------------------------------
  %% SG_BRACKET: invisible wrapper around the whole bracket.
  %% Its label is a single space (" ") so no title shows, and
  %% the "groupWrapper" class at the bottom hides its border.
  %% "direction LR" makes the bracket read left to right.
  %% ----------------------------------------------------------
  subgraph SG_BRACKET[" "]
    direction LR

    %% ========================================================
    %% AMERICAN LEAGUE
    %% Node IDs start with "AL_"; National League IDs use "NL_".
    %% ========================================================
    subgraph SG_AL["American League"]

      %% Stage 1: final division standings, best to worst.
      %% <b> marks the division winner; "WC" marks wild cards.
      %% <br/> is a line break inside a node label.
      subgraph SG_AL_STANDINGS["2026 final standings"]
        AL_EAST["<b>AL East</b><br/><b>Rays 98-64</b><br/>Yankees 93-68 · WC<br/>Red Sox 87-75 · WC<br/>Orioles 79-82<br/>Blue Jays 79-83"]:::nodeDivision
        AL_CENTRAL["<b>AL Central</b><br/><b>Guardians 85-77</b><br/>White Sox 84-78 · WC<br/>Twins 77-85<br/>Tigers 76-86<br/>Royals 69-93"]:::nodeDivision
        AL_WEST["<b>AL West</b><br/><b>Astros 81-81</b><br/>Rangers 80-82<br/>Mariners 76-86<br/>Athletics 64-98<br/>Angels 62-100"]:::nodeDivision
      end

      %% Stage 2: seeding.
      %% Division winners take seeds 1-3 by record, even when a
      %% wild card has a better record (Astros 81-81 is seeded
      %% above Yankees 93-68). "out" marks eliminated teams.
      subgraph SG_AL_SEEDING["Seeding"]
        AL_DIVISION_WINNERS["Division winners<br/>Rays, Guardians, Astros"]:::nodeDivisionWinner
        AL_WILD_CARD_POOL["Best 3 of the rest<br/>Yankees, Red Sox, White Sox"]:::nodeWildCard
        %% Seeds 1 and 2 got a bye past the Wild Card Series.
        AL_SEED_01["1 · Rays 98-64<br/>bye"]:::nodeDivisionWinner
        AL_SEED_02["2 · Guardians 85-77<br/>bye · out"]:::nodeDivisionWinner
        AL_SEED_03["3 · Astros 81-81<br/>out"]:::nodeDivisionWinner
        %% Seeds 4 and 5 share a node because they played each
        %% other.
        AL_SEED_04_05["4 · Yankees 93-68 · out<br/>5 · Red Sox 87-75 · out"]:::nodeWildCard
        AL_SEED_06["6 · White Sox 84-78<br/>out"]:::nodeWildCard
      end

      %% Stage 3: Wild Card Series, best of 3 (complete).
      %% First to 2 wins advances. <b> marks the winner.
      subgraph SG_AL_WILD_CARD["Wild Card Series · final"]
        AL_WILD_CARD_04_05["Best of 3<br/><b>Yankees</b> def. Red Sox 2-0<br/>G1 · Tue 9/29 · NYY 9-0<br/>G2 · Wed 9/30 · NYY 9-2"]:::nodeWildCardSeries
        AL_WILD_CARD_03_06["Best of 3<br/><b>White Sox</b> def. Astros 2-0<br/>G1 · Tue 9/29 · CWS 6-3<br/>G2 · Wed 9/30 · CWS 7-3"]:::nodeWildCardSeries
      end

      %% Stage 4: ALDS, best of 5 (in progress). First to 3 wins.
      %% Fixed bracket: seed 1 faces the 4/5 winner; seed 2
      %% faces the 3/6 winner. Higher seed hosts G1, G2, G5.
      subgraph SG_AL_DIVISION_SERIES["Division Series · final"]
        AL_DIVISION_SERIES_01["Best of 5<br/><b>Rays</b> def. Yankees 3-0<br/>G1 · Sat 10/3 · TB 1-0<br/>G2 · Mon 10/5 · TB 5-2<br/>G3 · Wed 10/7 · TB 4-3"]:::nodeDivisionSeries
        AL_DIVISION_SERIES_02["Best of 5<br/><b>Guardians</b> def. White Sox 3-2<br/>G1 · Sat 10/3 · CWS 3-0<br/>G2 · Mon 10/5 · CWS 4-3<br/>G3 · Wed 10/7 · CLE 9-3<br/>G4 · Thu 10/8 · CLE 9-5<br/>G5 · Sat 10/10 · CLE 2-0"]:::nodeDivisionSeries
      end

      %% Stage 5: ALCS, best of 7. First to 4 wins takes the
      %% AL pennant. 2-3-2 format: higher seed hosts G1, G2,
      %% G6, G7. Replace "@Hi"/"@Lo" with team codes once the
      %% matchup is set.
      AL_CHAMPIONSHIP["ALCS · Best of 7 · final<br/><b>Rays</b> def. Guardians 4-2<br/>G1 · Mon 10/12 · CLE 7-3<br/>G2 · Tue 10/13 · TB 3-1<br/>G3 · Thu 10/15 · CLE 3-2<br/>G4 · Sat 10/17 · TB 7-3<br/>G5 · Sun 10/18 · TB 3-1<br/>G6 · Mon 10/19 · TB 7-3"]:::nodeLeagueChampionship
    end

    %% ========================================================
    %% NATIONAL LEAGUE (same structure as the AL)
    %% ========================================================
    subgraph SG_NL["National League"]

      %% Stage 1: final division standings.
      subgraph SG_NL_STANDINGS["2026 final standings"]
        NL_EAST["<b>NL East</b><br/><b>Braves 94-68</b><br/>Phillies 88-74 · WC<br/>Marlins 80-82<br/>Nationals 77-85<br/>Mets 74-88"]:::nodeDivision
        NL_CENTRAL["<b>NL Central</b><br/><b>Brewers 103-59</b><br/>Cubs 89-73 · WC<br/>Pirates 82-80<br/>Cardinals 77-85<br/>Reds 75-87"]:::nodeDivision
        NL_WEST["<b>NL West</b><br/><b>Dodgers 100-62</b><br/>Padres 91-71 · WC<br/>D-backs 86-76<br/>Giants 65-97<br/>Rockies 58-104"]:::nodeDivision
      end

      %% Stage 2: seeding. The D-backs (86-76) finished
      %% two games behind the Phillies for the last spot.
      subgraph SG_NL_SEEDING["Seeding"]
        NL_DIVISION_WINNERS["Division winners<br/>Brewers, Dodgers, Braves"]:::nodeDivisionWinner
        NL_WILD_CARD_POOL["Best 3 of the rest<br/>Padres, Cubs, Phillies"]:::nodeWildCard
        NL_SEED_01["1 · Brewers 103-59<br/>bye"]:::nodeDivisionWinner
        NL_SEED_02["2 · Dodgers 100-62<br/>bye · out"]:::nodeDivisionWinner
        NL_SEED_03["3 · Braves 94-68<br/>out"]:::nodeDivisionWinner
        NL_SEED_04_05["4 · Padres 91-71 · out<br/>5 · Cubs 89-73 · out"]:::nodeWildCard
        NL_SEED_06["6 · Phillies 88-74<br/>out"]:::nodeWildCard
      end

      %% Stage 3: Wild Card Series, best of 3 (complete).
      %% Braves-Phillies was the only series to need Game 3.
      subgraph SG_NL_WILD_CARD["Wild Card Series · final"]
        NL_WILD_CARD_04_05["Best of 3<br/><b>Padres</b> def. Cubs 2-0<br/>G1 · Tue 9/29 · SD 8-0<br/>G2 · Wed 9/30 · SD 4-1"]:::nodeWildCardSeries
        NL_WILD_CARD_03_06["Best of 3<br/><b>Braves</b> def. Phillies 2-1<br/>G1 · Tue 9/29 · ATL 5-3<br/>G2 · Wed 9/30 · PHI 4-3 (10)<br/>G3 · Thu 10/1 · ATL 6-2"]:::nodeWildCardSeries
      end

      %% Stage 4: NLDS, best of 5 (in progress).
      subgraph SG_NL_DIVISION_SERIES["Division Series · final"]
        NL_DIVISION_SERIES_01["Best of 5<br/><b>Brewers</b> def. Padres 3-1<br/>G1 · Sat 10/3 · MIL 3-2<br/>G2 · Sun 10/4 · MIL 4-3<br/>G3 · Tue 10/6 · SD 4-3<br/>G4 · Wed 10/7 · MIL 3-1"]:::nodeDivisionSeries
        NL_DIVISION_SERIES_02["Best of 5<br/><b>Dodgers</b> def. Braves 3-1<br/>G1 · Sat 10/3 · LAD 5-3<br/>G2 · Sun 10/4 · ATL 3-2<br/>G3 · Tue 10/6 · LAD 3-1<br/>G4 · Wed 10/7 · LAD 4-1"]:::nodeDivisionSeries
      end

      %% Stage 5: NLCS, best of 7. 2-3-2 format: higher seed
      %% hosts G1, G2, G6, G7.
      NL_CHAMPIONSHIP["NLCS · Best of 7 · final<br/><b>Brewers</b> def. Dodgers 4-0<br/>G1 · Sun 10/11 · MIL 2-1<br/>G2 · Mon 10/12 · MIL 7-4<br/>G3 · Wed 10/14 · MIL 6-2<br/>G4 · Thu 10/15 · MIL 6-4"]:::nodeLeagueChampionship
    end

    %% Final stage: the two pennant winners meet. Best of 7.
    %% The team with the better regular-season record hosts
    %% G1, G2, G6, G7. Every possible NL champion has a
    %% better record than either AL team, so "@NL" hosts those.
    WORLD_SERIES["World Series · Best of 7<br/><b>Rays</b> vs <b>Brewers</b><br/>G1 · Fri 10/23 · @MIL<br/>G2 · Sat 10/24 · @MIL<br/>G3 · Mon 10/26 · @TB<br/>G4 · Tue 10/27 · @TB<br/>G5* · Wed 10/28 · @TB<br/>G6* · Fri 10/30 · @MIL<br/>G7* · Sat 10/31 · @MIL<br/>* if necessary"]:::nodeWorldSeries

    %% --------------------------------------------------------
    %% EDGES: AMERICAN LEAGUE
    %% "A & B --> C & D" links every left node to every right
    %% node.
    %% --------------------------------------------------------
    %% Each division feeds a winner and wild card candidates.
    AL_EAST & AL_CENTRAL & AL_WEST --> AL_DIVISION_WINNERS & AL_WILD_CARD_POOL
    %% Winners are ranked into seeds 1-3.
    AL_DIVISION_WINNERS --> AL_SEED_01 & AL_SEED_02 & AL_SEED_03
    %% The top 3 remaining records become seeds 4-6.
    AL_WILD_CARD_POOL --> AL_SEED_04_05 & AL_SEED_06
    %% Wild Card Series matchups.
    AL_SEED_04_05 --> AL_WILD_CARD_04_05
    AL_SEED_03 & AL_SEED_06 --> AL_WILD_CARD_03_06
    %% Byes meet Wild Card winners in the Division Series.
    AL_SEED_01 & AL_WILD_CARD_04_05 --> AL_DIVISION_SERIES_01
    AL_SEED_02 & AL_WILD_CARD_03_06 --> AL_DIVISION_SERIES_02
    %% Division Series winners play for the pennant.
    AL_DIVISION_SERIES_01 & AL_DIVISION_SERIES_02 --> AL_CHAMPIONSHIP

    %% --------------------------------------------------------
    %% EDGES: NATIONAL LEAGUE (mirrors the AL)
    %% --------------------------------------------------------
    NL_EAST & NL_CENTRAL & NL_WEST --> NL_DIVISION_WINNERS & NL_WILD_CARD_POOL
    NL_DIVISION_WINNERS --> NL_SEED_01 & NL_SEED_02 & NL_SEED_03
    NL_WILD_CARD_POOL --> NL_SEED_04_05 & NL_SEED_06
    NL_SEED_04_05 --> NL_WILD_CARD_04_05
    NL_SEED_03 & NL_SEED_06 --> NL_WILD_CARD_03_06
    NL_SEED_01 & NL_WILD_CARD_04_05 --> NL_DIVISION_SERIES_01
    NL_SEED_02 & NL_WILD_CARD_03_06 --> NL_DIVISION_SERIES_02
    NL_DIVISION_SERIES_01 & NL_DIVISION_SERIES_02 --> NL_CHAMPIONSHIP

    %% Both pennant winners advance to the World Series.
    AL_CHAMPIONSHIP & NL_CHAMPIONSHIP --> WORLD_SERIES
  end

  %% ----------------------------------------------------------
  %% RULES
  %% One card per round, colored to match that round in the
  %% bracket, plus neutral cards for context.
  %% ----------------------------------------------------------
  subgraph SG_RULES["How the postseason works"]
    direction LR
    %% Round 1: seeds 3-6 play; seeds 1 and 2 rest.
    RULE_WILD_CARD_SERIES["<b>1. Wild Card Series</b><br/>Best of 3<br/>Seed 3 hosts 6, seed 4 hosts 5<br/>Seeds 1 and 2 get a bye<br/>Higher seed hosts every game"]:::nodeWildCardSeries
    %% Round 2: MLB does not reseed, so matchups are fixed.
    RULE_DIVISION_SERIES["<b>2. Division Series</b><br/>Best of 5<br/>Seed 1 plays the 4/5 winner<br/>Seed 2 plays the 3/6 winner<br/>Fixed bracket, no reseeding"]:::nodeDivisionSeries
    %% Round 3: produces each league's pennant winner.
    RULE_LEAGUE_CHAMPIONSHIP["<b>3. League Championship</b><br/>Best of 7<br/>Decides the AL and<br/>NL champions"]:::nodeLeagueChampionship
    %% Round 4: the final.
    RULE_WORLD_SERIES["<b>4. World Series</b><br/>Best of 7<br/>AL champion vs<br/>NL champion"]:::nodeWorldSeries
    %% Context: why seeding and division titles matter.
    RULE_WHY_IT_MATTERS["<b>Why it matters</b><br/>A division title guarantees<br/>a spot and a top-3 seed<br/>A bye skips a short,<br/>high-variance series<br/>Any qualifier can still win it all"]:::nodeNote
    %% Context: how ties in the standings are resolved.
    RULE_TIEBREAKERS["<b>Tiebreakers</b><br/>Standings ties are settled<br/>by formula, starting with<br/>head-to-head record<br/>No one-game playoff"]:::nodeNote
    %% Context: how to read the game lines in each series box.
    RULE_GAME_LINES["<b>Reading the game lines</b><br/>@XX = home team<br/>@Hi / @Lo = higher / lower seed<br/>@NL / @AL = World Series host<br/>* = if necessary"]:::nodeNote
    %% Invisible links keep the cards in one row, in order.
    RULE_WILD_CARD_SERIES ~~~ RULE_DIVISION_SERIES ~~~ RULE_LEAGUE_CHAMPIONSHIP ~~~ RULE_WORLD_SERIES ~~~ RULE_WHY_IT_MATTERS ~~~ RULE_TIEBREAKERS ~~~ RULE_GAME_LINES
  end

  %% ----------------------------------------------------------
  %% LEGEND
  %% One sample node per color class, so it always matches.
  %% ----------------------------------------------------------
  subgraph SG_LEGEND["Legend"]
    direction LR
    LEGEND_DIVISION["Division"]:::nodeDivision
    LEGEND_DIVISION_WINNER["Division winner"]:::nodeDivisionWinner
    LEGEND_WILD_CARD["Wild card team"]:::nodeWildCard
    LEGEND_WILD_CARD_SERIES["Wild Card Series"]:::nodeWildCardSeries
    LEGEND_DIVISION_SERIES["Division Series"]:::nodeDivisionSeries
    LEGEND_LEAGUE_CHAMPIONSHIP["League Championship"]:::nodeLeagueChampionship
    LEGEND_WORLD_SERIES["World Series"]:::nodeWorldSeries
    %% "~~~" is an invisible link that keeps the legend in one
    %% row, in this order.
    LEGEND_DIVISION ~~~ LEGEND_DIVISION_WINNER ~~~ LEGEND_WILD_CARD ~~~ LEGEND_WILD_CARD_SERIES ~~~ LEGEND_DIVISION_SERIES ~~~ LEGEND_LEAGUE_CHAMPIONSHIP ~~~ LEGEND_WORLD_SERIES
  end

  %% Invisible links that stack the three blocks in order:
  %% bracket on top, rules in the middle, legend at the bottom.
  SG_BRACKET ~~~ SG_RULES ~~~ SG_LEGEND

  %% ==========================================================
  %% STYLES (named CSS colors)
  %% Pale fill, stronger stroke, dark text from one family.
  %% ==========================================================
  %% Coral: divisions.
  classDef nodeDivision fill:mistyrose,stroke:sienna,stroke-width:0.5px,color:maroon
  %% Purple: division winners and seeds 1-3.
  classDef nodeDivisionWinner fill:lavender,stroke:slateblue,stroke-width:0.5px,color:darkslateblue
  %% Teal: wild card teams and seeds 4-6.
  classDef nodeWildCard fill:honeydew,stroke:teal,stroke-width:0.5px,color:darkslategray
  %% Pink: Wild Card Series games.
  classDef nodeWildCardSeries fill:lavenderblush,stroke:palevioletred,stroke-width:0.5px,color:mediumvioletred
  %% Gray: Division Series.
  classDef nodeDivisionSeries fill:whitesmoke,stroke:dimgray,stroke-width:0.5px,color:black
  %% Blue: League Championship Series.
  classDef nodeLeagueChampionship fill:aliceblue,stroke:steelblue,stroke-width:0.5px,color:midnightblue
  %% Gold: World Series.
  classDef nodeWorldSeries fill:cornsilk,stroke:darkgoldenrod,stroke-width:0.5px,color:saddlebrown
  %% Neutral: context cards in the rules section.
  classDef nodeNote fill:white,stroke:silver,stroke-width:0.5px,color:black

  %% Container styles.
  %% Dashed outline around each league.
  classDef groupLeague fill:white,stroke:gray,stroke-width:1px,stroke-dasharray:5 4
  %% Thin outline around each stage.
  classDef groupStage fill:white,stroke:silver,stroke-width:0.5px
  %% Thin outline around the rules and legend blocks.
  classDef groupLegend fill:white,stroke:gray,stroke-width:0.5px
  %% Invisible SG_BRACKET wrapper.
  classDef groupWrapper fill:white,stroke:none

  %% Subgraphs are styled with "class" (":::" only works on
  %% nodes).
  class SG_AL,SG_NL groupLeague
  class SG_AL_STANDINGS,SG_AL_SEEDING,SG_AL_WILD_CARD,SG_AL_DIVISION_SERIES,SG_NL_STANDINGS,SG_NL_SEEDING,SG_NL_WILD_CARD,SG_NL_DIVISION_SERIES groupStage
  class SG_RULES,SG_LEGEND groupLegend
  class SG_BRACKET groupWrapper
```

## Updating this document

Each game in the full bracket is a single line inside its series box. After a game, replace the upcoming line with the result (for example, change `G2 · Mon 10/5 · @TB` to `G2 · Mon 10/5 · TB 4-2`) and update the series status line. Delete any "if necessary" games that aren't played. When a series ends, replace the placeholder in the next round (such as `TB/NYY`) with the winner, and swap `@Hi`/`@Lo` for team codes once the matchup is set. Also refresh the "Last updated" line at the top.

## Appendix: Mermaid reference

This appendix explains the Mermaid syntax used in this document's two diagrams, so you can read and change them confidently. Everything here was checked against Mermaid 12.1 (the version in mermaid-cli 12.0). The snippets use plain `text` fences so they don't render as diagrams.

### A.1 How each diagram is laid out

Both diagrams follow the same order from top to bottom:

1. **YAML front matter** (between `---` lines), which pins the theme, layout engine and spacing. It must be first.
2. **Comments** (`%%`) describing the diagram and how to update it.
3. **The diagram type line**, `flowchart LR` or `flowchart TB`.
4. **Subgraphs and nodes**, the boxes and the groups around them.
5. **Edges**, the arrows between nodes.
6. **Style definitions** (`classDef`) and assignments (`class`).

Mermaid reads the whole diagram before drawing, so `classDef` lines can sit at the bottom even though the nodes above them already use those classes.

### A.2 Comments

A line starting with `%%` is a comment and is ignored when drawing. Inside the YAML front matter, comments use `#` instead (A.3).

```text
%% This is a comment.
%% ------------------------------------------------------------
```

**Watch out for bare `%%` lines.** A line containing only `%%` breaks parsing when it appears *before* the `flowchart` line, with an error like "Parse error on line 1". The same bare line inside the diagram body is harmless. Also, no `%%` comment of any kind can go above the front matter's opening `---`; that is a parse error too. To be safe, always put text after `%%`, such as `%% ---`. This check should find nothing:

```text
grep -nE '^\s*%%\s*$' mlb-playoff-2026.md
```

### A.3 Configuration: YAML front matter

Each diagram starts with a YAML block between two `---` lines that holds its configuration under a `config:` key. Its job here is to pin the diagram's look, so it renders the same in VS Code, mmdc and GitHub instead of inheriting each viewer's defaults (including a viewer's dark theme).

```text
---
# YAML comments start with #.
config:
  theme: base
  layout: dagre
  flowchart:
    curve: basis
---
%% Mermaid comments go after the front matter.
flowchart LR
```

Rules:

- **It must be the very first line of the diagram.** Even a `%%` comment above the opening `---` is a parse error.
- **Indentation matters.** Nested settings are indented two spaces under their parent (`flowchart:`, then `curve:` beneath it). Use spaces, not tabs.
- **Comments use `#`,** on their own line or after a value. This document explains each setting with a `#` comment right above it.
- **Quotes are optional** for simple values such as `white` or `dagre`.
- **Requires Mermaid 10.5 or newer.** An older renderer doesn't error; it silently ignores the block and draws with its own theme and layout engine. If a viewer shows default colors or right-angle lines, check its Mermaid version.

| Key | Value in this document | What it does |
|---|---|---|
| `theme` | `base` | The only built-in theme meant to be customized with `themeVariables`. |
| `layout` | `dagre` | Picks the layout engine. See A.4. |
| `themeVariables.background` | `white` | Canvas color. |
| `themeVariables.primaryColor` | `white` | Default node fill, before any `classDef`. |
| `themeVariables.primaryTextColor` | `black` | Default node text. |
| `themeVariables.primaryBorderColor` | `silver` | Default node border. |
| `themeVariables.textColor` | `darkslategray` | General text outside nodes. |
| `themeVariables.titleColor` | `darkslategray` | Subgraph titles. |
| `themeVariables.lineColor` | `dimgray` | Arrows and connecting lines. |
| `themeVariables.edgeLabelBackground` | `white` | Box behind edge labels such as "bye". |
| `themeVariables.clusterBkg` | `white` | Default subgraph fill. |
| `themeVariables.clusterBorder` | `silver` | Default subgraph border. |
| `flowchart.curve` | `basis` | Line shape: `basis` gives gentle curves; `step` gives right angles. |
| `flowchart.nodeSpacing` | `50` | Space between nodes in the same column or row. |
| `flowchart.rankSpacing` | `50` | Space between successive columns (in `LR`) or rows (in `TB`). |
| `flowchart.htmlLabels` | `true` | Lets labels use HTML such as `<b>` and `<br/>`. |
| `flowchart.wrappingWidth` | `400` (full diagram only) | Width at which label text wraps. The default of about 200px split long game lines in two. |

`themeVariables` accept named CSS colors, which is why this document has no hex values. Node colors don't come from `themeVariables`; they come from the `classDef` lines (A.7).

**Older form: the init directive.** Before front matter, configuration went in a special JSON comment placed before the `flowchart` line, `%%{init: { "theme": "base", "layout": "dagre" }}%%`. Mermaid now marks this as deprecated. It still works, and it's the fallback for a viewer stuck on a Mermaid version older than 10.5. This document used it until Oct. 23, 2026; switching to front matter changed nothing in the rendered diagrams.

### A.4 Layout engines: dagre vs. ELK

The layout engine decides where every box goes and how lines are routed between them. Mermaid has two for flowcharts.

| | dagre | ELK |
|---|---|---|
| Default in | Mermaid itself, VS Code preview, GitHub | mermaid-cli (`mmdc`) 12 |
| Line shape | Follows `flowchart.curve` (`basis` = curves, `step` = right angles) | Always right angles with small rounded corners; ignores `flowchart.curve` |
| Subgraph `direction` | Respected | Ignored, so a left-to-right group inside a top-to-bottom chart collapses |
| Line routing | Simpler; lines can cross or share segments | Cleaner, with fewer overlaps |
| Viewer support | Everywhere | Varies; may be unavailable on GitHub |

This document pins `layout: dagre` because the full diagram depends on subgraph `direction`. Its outer chart is top to bottom (bracket, then rules, then legend), and the bracket inside runs left to right. Under ELK the bracket stacks vertically into a tall, hard-to-read column. If one viewer shows right-angle lines while another shows curves, the two are using different layout engines.

**Right angles with dagre:** set `curve: step` (or `stepBefore` / `stepAfter`, which change where the turn happens). Expect rougher routing than ELK, with some lines sharing segments.

### A.5 Nodes and labels

A node is an ID followed by a label in brackets:

```text
AL_SEED_01["1 · Rays 98-64<br/>bye"]:::nodeDivisionWinner
```

- **ID** (`AL_SEED_01`): used to connect and style the node; never shown. IDs must be unique within a diagram, so the two diagrams can reuse names such as `WORLD_SERIES` without conflict.
- **Label** (`"1 · Rays 98-64<br/>bye"`): the text shown. Quote labels that contain spaces or punctuation.
- **`<br/>`** starts a new line, and **`<b>...</b>`** makes text bold. Both need `htmlLabels: true`.
- **`:::nodeDivisionWinner`** assigns a style class (A.7).
- `["..."]` draws a rectangle. Other brackets draw other shapes, such as `("...")` for rounded corners and `{"..."}` for a diamond; this document uses only rectangles.

### A.6 Edges, subgraphs and direction

**Edges**

| Syntax | Meaning |
|---|---|
| `A --> B` | Arrow from A to B. |
| `A -- "bye" --> B` | Arrow with a text label. |
| `A & B --> C` | Arrows from both A and B to C. |
| `A & B --> C & D` | Arrows from each of A and B to each of C and D (four arrows). |
| `A ~~~ B` | Invisible link: draws nothing, but the layout engine treats A and B as connected. |

Invisible links do the layout work in this document. `RULE_WILD_CARD_SERIES ~~~ RULE_DIVISION_SERIES ~~~ ...` holds the rules cards in one row and in order, and `SG_BRACKET ~~~ SG_RULES ~~~ SG_LEGEND` stacks the three blocks with the legend at the bottom. Without a link, a node or group with no connections can land anywhere.

**Subgraphs** group nodes inside a labeled box:

```text
subgraph SG_AL_SEEDING["Seeding"]
  AL_SEED_01["..."]
end
```

Subgraphs can be nested; this document goes three levels deep (wrapper, league, stage). The invisible wrapper hides its title by using a single space as the label: `subgraph SG_BRACKET[" "]`.

**Direction**

| Code | Flow |
|---|---|
| `LR` | Left to right |
| `RL` | Right to left |
| `TB` or `TD` | Top to bottom |
| `BT` | Bottom to top |

The direction on the `flowchart` line applies to the whole diagram. A `direction LR` line inside a subgraph overrides it for that group, but only under dagre (A.4).

### A.7 Styling: `classDef`, `:::` and `class`

**Defining a class.** `classDef` names a set of CSS-style properties:

```text
classDef nodeDivisionWinner fill:lavender,stroke:slateblue,stroke-width:0.5px,color:darkslateblue
```

- Separate properties with commas. This document leaves no spaces after them.
- `fill` is the background, `stroke` the border, `stroke-width` its thickness, and `color` the text. `stroke-dasharray:5 4` makes a dashed border (used for the league outlines).
- `fill:none` makes a box transparent. This document uses `fill:white` for groups instead, so subgraph titles stay readable on a dark page.
- Colors can be named CSS colors (`lavender`) or hex (`#e6e6fa`).

**Applying a class with `:::`.** Append `:::className` directly after a node, with no spaces.

| Where | Works? | Example |
|---|---|---|
| On a node definition | Yes | `AL_SEED_01["..."]:::nodeDivisionWinner` |
| Inline inside an edge | Yes | `A:::nodeWildCard --> B` |
| On a `subgraph` line | **No**, parse error | `subgraph G["Group"]:::groupStage` |
| Two classes chained | **No**, parse error | `A:::c1:::c2` |

**Applying a class with `class`.** A separate statement, usually near the bottom:

```text
class SG_AL,SG_NL groupLeague
```

- The comma-separated list is of **IDs**, and the class name comes last.
- This is the only way to style a **subgraph**, which is why every `group*` class is applied with `class`.
- One class per statement. `class B c1,c2` does *not* apply two classes; Mermaid treats `c1,c2` as a single class name that matches nothing. To give a node two classes, use two statements, `class B c1` and `class B c2`, and the styles combine.

**`classDef default`.** A class named `default` applies to every node without being assigned. This document doesn't use it, because every node gets an explicit class.

**`style`.** `style B fill:lavender` styles one node directly. It works, but a `classDef` keeps colors in one place, so this document uses classes only.

### A.8 Naming conventions in this document

| Prefix | Used for | Example |
|---|---|---|
| `SG_` | Subgraphs | `SG_AL_DIVISION_SERIES` |
| `AL_`, `NL_` | Nodes belonging to one league | `AL_SEED_04_05` |
| `RULE_` | Cards in the rules strip | `RULE_TIEBREAKERS` |
| `LEGEND_` | Legend swatches | `LEGEND_WILD_CARD` |
| `node*` | Classes for nodes | `nodeWildCardSeries` |
| `group*` | Classes for subgraphs | `groupStage` |

Each legend swatch uses the same class as the nodes it describes, so changing a `classDef` updates the bracket and the legend together.

### A.9 Rendering and testing

- **VS Code:** renders `mermaid` code blocks in the Markdown preview with a Mermaid preview extension.
- **Command line:** mermaid-cli renders a diagram saved to its own file:

  ```text
  npx mmdc -i diagram.mmd -o diagram.png -s 2 -b transparent
  ```

  `-s` sets the scale (`4` gives print quality), and `-b transparent` leaves the background clear so you can check the diagram on a dark page.
- **GitHub:** renders `mermaid` code blocks in Markdown automatically, but runs its own Mermaid version, which may lag behind. Check the file there after big config changes.
- **After every edit:** render both diagrams to catch parse errors, and run the bare-`%%` check from A.2.

## Sources

- [MLB.com: 2026 postseason schedule, results and how to watch](https://www.mlb.com/news/2026-mlb-playoff-and-world-series-schedule)
- [MLB.com postseason hub](https://www.mlb.com/postseason)
- [Baseball Nut: standings and live bracket](https://baseballnut.app/standings)
- [Mermaid: flowchart syntax](https://mermaid.js.org/syntax/flowchart.html)
- [Mermaid: configuration](https://mermaid.js.org/config/configuration.html)
