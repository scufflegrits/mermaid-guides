# MLB Playoffs 2026: Structure, Rules and Bracket

*Snapshot updated Sunday, Oct. 4, 2026. Results are complete through Saturday, Oct. 3. Games dated Oct. 4 or later are shown as scheduled, even if they have since started or finished.*

## How MLB is organized

Major League Baseball has 30 teams split into two leagues, the **American League (AL)** and the **National League (NL)**. Each league has three divisions (East, Central and West) of five teams each. Teams are scheduled to play 162 regular-season games; a final record can total 161 if a postponed game is not made up.

| League | East                                       | Central                                     | West                                         |
| ------ | ------------------------------------------ | ------------------------------------------- | -------------------------------------------- |
| **AL** | Orioles, Red Sox, Yankees, Rays, Blue Jays | White Sox, Guardians, Tigers, Royals, Twins | Athletics, Astros, Angels, Mariners, Rangers |
| **NL** | Braves, Marlins, Mets, Phillies, Nationals | Cubs, Reds, Brewers, Pirates, Cardinals     | D-backs, Rockies, Dodgers, Padres, Giants    |

## Making the playoffs

Each league sends six teams to the postseason, 12 in total.

**Division winners (seeds 1–3).** The team with the best record in each division wins it. The three division winners are seeded 1 through 3 by regular-season winning percentage, with tiebreakers where needed.

**Wild cards (seeds 4–6).** The wild cards are the three teams with the best records among everyone else in the league, regardless of division. They are seeded 4 through 6 by regular-season winning percentage, with tiebreakers where needed.

Division winners always outrank wild cards. A division winner with a worse record than a wild card still gets the higher seed. In 2026 the Astros won the AL West at 81-81 and were seeded third, ahead of the 93-68 Yankees.

**Tiebreakers.** Since 2022, ties that affect a postseason berth or seed are settled by regular-season results, starting with head-to-head record, rather than by a one-game playoff.

## The rounds

1. **Wild Card Series (best of 3).** Seed 3 hosts seed 6, and seed 4 hosts seed 5. The higher seed hosts every game. Seeds 1 and 2 get a bye.
1. **Division Series (best of 5).** Seed 1 plays the 4/5 winner, and seed 2 plays the 3/6 winner. The bracket is fixed, so MLB does not reseed after the first round. The higher seed hosts Games 1, 2 and 5 (a 2-2-1 format).
1. **League Championship Series (best of 7).** The two Division Series winners in each league play for the pennant: the ALCS decides the AL champion and the NLCS decides the NL champion. The higher seed hosts Games 1, 2, 6 and 7 (a 2-3-2 format).
1. **World Series (best of 7).** The AL champion plays the NL champion. The team with the better regular-season record hosts Games 1, 2, 6 and 7, regardless of league seed. If their records match, MLB applies its tiebreaker rules.

## Why it matters

Winning a division guarantees a playoff spot and a top-three seed. The top two division winners in each league advance directly to the Division Series, avoiding elimination in the best-of-three opener and gaining rest. Wild-card teams can still win the pennant and World Series.

## The bracket at a glance

This is the format for one league. The AL and NL each run an identical bracket, and their champions meet in the World Series.

```mermaid
%% ============================================================
%% MLB PLAYOFF BRACKET, ONE LEAGUE (HIGH-LEVEL VIEW)
%% Six seeds enter; the AL and NL each run this bracket.
%% ============================================================
%% ----------------------------------------------------------
%% CONFIGURATION
%% Pins this diagram's look so it renders the same in every
%% viewer (GitHub light or dark mode, VS Code, mmdc) instead
%% of inheriting the viewer's theme and layout engine.
%% - "theme": "base" is the only theme meant to be customized.
%% - "layout": "dagre" keeps the classic engine GitHub uses.
%%   ELK (the mmdc 12 default) ignores subgraph "direction"
%%   and would stack the rounds top to bottom.
%% - "themeVariables" set the canvas, lines, edge labels and
%%   subgraph boxes. Node colors come from the classDef
%%   lines at the bottom, not from these variables.
%% - Subgraph titles use dark text, so the group classDefs
%%   fill containers white to keep titles readable on a
%%   dark page.
%% - "curve": "monotoneX" draws a line straight wherever its
%%   route is straight and curves it only where it bends.
%%   ("basis" curves every bend more widely; "linear" leaves
%%   sharp kinks.)
%% - "flowchart" also pins Mermaid's default spacing
%%   and HTML labels (needed for <b> and <br/>).
%% ----------------------------------------------------------
%%{init: {
  "theme": "base",
  "layout": "dagre",
  "themeVariables": {
    "background": "#ffffff",
    "primaryColor": "#ffffff",
    "primaryTextColor": "#000000",
    "primaryBorderColor": "#c0c0c0",
    "textColor": "#2f4f4f",
    "titleColor": "#2f4f4f",
    "lineColor": "#696969",
    "edgeLabelBackground": "#ffffff",
    "clusterBkg": "#ffffff",
    "clusterBorder": "#c0c0c0"
  },
  "flowchart": {
    "curve": "monotoneX",
    "nodeSpacing": 50,
    "rankSpacing": 50,
    "htmlLabels": true
  }
}}%%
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
    %% Each bye is a dashed pass-through node in this round's
    %% column, listed in bracket order, so every Division
    %% Series line arrives from the same column without
    %% crossing another line.
    subgraph SG_WILD_CARD_SERIES["Wild Card Series"]
      BYE_01["bye"]:::nodeBye
      WILD_CARD_04_05["4 hosts 5<br/>Best of 3"]:::nodeWildCardSeries
      BYE_02["bye"]:::nodeBye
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

    %% Seeds 1 and 2 pass through their bye to the Division
    %% Series ("---" draws a line without an arrowhead).
    SEED_04 & SEED_05 --> WILD_CARD_04_05
    SEED_03 & SEED_06 --> WILD_CARD_03_06
    SEED_01 --- BYE_01 --> DIVISION_SERIES_01
    WILD_CARD_04_05 --> DIVISION_SERIES_01
    SEED_02 --- BYE_02 --> DIVISION_SERIES_02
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
  classDef nodeBye fill:white,stroke:silver,stroke-width:0.5px,stroke-dasharray:3 3,color:dimgray
  classDef groupStage fill:white,stroke:silver,stroke-width:0.5px
  class SG_SEEDS,SG_WILD_CARD_SERIES,SG_DIVISION_SERIES groupStage
  %% Invisible SG_BRACKET wrapper: white fill, no border.
  classDef groupWrapper fill:white,stroke:none
  class SG_BRACKET groupWrapper
```

## The 2026 field

| Seed | American League   | National League  | Qualification        |
| ---- | ----------------- | ---------------- | -------------------- |
| 1    | Rays (98-64)      | Brewers (103-59) | Division winner; bye |
| 2    | Guardians (85-77) | Dodgers (100-62) | Division winner; bye |
| 3    | Astros (81-81)    | Braves (94-68)   | Division winner      |
| 4    | Yankees (93-68)   | Padres (91-71)   | First wild card      |
| 5    | Red Sox (87-75)   | Cubs (89-73)     | Second wild card     |
| 6    | White Sox (84-78) | Phillies (88-74) | Third wild card      |

The Astros' division title gave them the AL's third seed despite the Yankees' better record. The D-backs (86-76) missed the NL's last wild-card spot by two games.

**Wild Card Series results.** The Yankees swept the Red Sox, the White Sox swept the Astros and the Padres swept the Cubs, all 2-0. The Braves beat the Phillies 2-1 in the only series to need a third game.

### Division Series after Game 1

| League | Matchup (seed)                 | Game 1 result | Series after Oct. 3 | Game 2 date and host |
| ------ | ------------------------------ | ------------- | ------------------- | -------------------- |
| AL     | Rays (1) vs Yankees (4)        | TB 1, NYY 0   | TB leads 1-0        | Mon, Oct. 5 · TB     |
| AL     | Guardians (2) vs White Sox (6) | CWS 3, CLE 0  | CWS leads 1-0       | Mon, Oct. 5 · CLE    |
| NL     | Brewers (1) vs Padres (4)      | MIL 3, SD 2   | MIL leads 1-0       | Sun, Oct. 4 · MIL    |
| NL     | Dodgers (2) vs Braves (3)      | LAD 5, ATL 3  | LAD leads 1-0       | Sun, Oct. 4 · LAD    |

This table and the bracket below use the snapshot cutoff above. For subsequent results, use [MLB's postseason schedule](https://www.mlb.com/postseason).

## Key dates

| Round            | Dates (2026)      |
| ---------------- | ----------------- |
| Wild Card Series | Sept. 29 – Oct. 1 |
| Division Series  | Oct. 3 – Oct. 10  |
| NLCS             | Oct. 11 – Oct. 19 |
| ALCS             | Oct. 12 – Oct. 20 |
| World Series     | Oct. 23 – Oct. 31 |

Games 4 and 5 of the Division Series, and Games 5 through 7 of the LCS and World Series, are played only if needed. A World Series Game 7 would fall on Halloween. All dates come from MLB's published schedule and are subject to change.

## Full 2026 bracket

This diagram follows each league from final standings through seeding and every round to the World Series. Each series box lists completed results through Oct. 3 and the remaining scheduled games.

**Reading the game lines:**

| Example                  | Meaning                                                      |
| ------------------------ | ------------------------------------------------------------ |
| `G1 · Sat 10/3 · TB 1-0` | Played: winner and score                                     |
| `G2 · Mon 10/5 · @TB`    | Upcoming: `@` marks the home team                            |
| `G4* · Thu 10/8 · @NYY`  | Played only if necessary                                     |
| `@Hi` / `@Lo`            | Higher / lower seed hosts (World Series: Hi = better record) |

**Team codes:** AL: BOS = Red Sox, CLE = Guardians, CWS = White Sox, HOU = Astros, NYY = Yankees, TB = Rays. NL: ATL = Braves, CHC = Cubs, LAD = Dodgers, MIL = Brewers, PHI = Phillies, SD = Padres. A game score lists the winner first; `@` identifies the home team for an upcoming game.

```mermaid
%% ============================================================
%% 2026 MLB POSTSEASON: FROM REGULAR SEASON TO WORLD SERIES
%% Populated with final 2026 regular-season records.
%% Snapshot updated Sunday, Oct. 4, 2026: Wild Card Series
%% final and Division Series Game 1 final; later games are
%% shown as scheduled, regardless of current live status.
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
%% matchup placeholder in the next round (e.g. "TB/NYY")
%% and mark the eliminated team "out" in its seed node.
%% Render after every edit; if the bracket stacks top to
%% bottom, the "dagre" layout setting below was lost.
%% ============================================================

%% ----------------------------------------------------------
%% CONFIGURATION
%% Pins this diagram's look so it renders the same in every
%% viewer (GitHub light or dark mode, VS Code, mmdc) instead
%% of inheriting the viewer's theme and layout engine.
%% - "theme": "base" is the only theme meant to be customized.
%% - "layout": "dagre" keeps the classic engine GitHub uses.
%%   ELK (the mmdc 12 default) ignores subgraph "direction"
%%   and would stack the bracket top to bottom.
%% - "themeVariables" set the canvas, lines, edge labels and
%%   subgraph boxes. Node colors come from the classDef
%%   lines at the bottom, not from these variables.
%% - Subgraph titles use dark text, so the group classDefs
%%   fill containers white to keep titles readable on a
%%   dark page.
%% - "curve": "monotoneX" draws a line straight wherever its
%%   route is straight and curves it only where it bends.
%%   ("basis" curves every bend more widely; "linear" leaves
%%   sharp kinks.)
%% - "flowchart" also pins Mermaid's default spacing
%%   and HTML labels (needed for <b> and <br/>).
%% - "wrappingWidth": 400 widens the point where node text
%%   wraps (default 200), so each game line stays on one
%%   row instead of turning series boxes tall and narrow.
%% ----------------------------------------------------------
%%{init: {
  "theme": "base",
  "layout": "dagre",
  "themeVariables": {
    "background": "#ffffff",
    "primaryColor": "#ffffff",
    "primaryTextColor": "#000000",
    "primaryBorderColor": "#c0c0c0",
    "textColor": "#2f4f4f",
    "titleColor": "#2f4f4f",
    "lineColor": "#696969",
    "edgeLabelBackground": "#ffffff",
    "clusterBkg": "#ffffff",
    "clusterBorder": "#c0c0c0"
  },
  "flowchart": {
    "curve": "monotoneX",
    "nodeSpacing": 50,
    "rankSpacing": 50,
    "htmlLabels": true,
    "wrappingWidth": 400
  }
}}%%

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
        AL_SEED_01["1 · Rays 98-64"]:::nodeDivisionWinner
        AL_SEED_02["2 · Guardians 85-77"]:::nodeDivisionWinner
        AL_SEED_03["3 · Astros 81-81<br/>out"]:::nodeDivisionWinner
        %% Seeds 4 and 5 share a node because they played each
        %% other.
        AL_SEED_04_05["4 · Yankees 93-68<br/>5 · Red Sox 87-75 · out"]:::nodeWildCard
        AL_SEED_06["6 · White Sox 84-78"]:::nodeWildCard
      end

      %% Stage 3: Wild Card Series, best of 3 (complete).
      %% First to 2 wins advances. <b> marks the winner.
      %% The dashed "bye" nodes carry seeds 1 and 2 through this
      %% round; their order (bye, 4/5, bye, 3/6) keeps the
      %% bracket lines from crossing.
      subgraph SG_AL_WILD_CARD["Wild Card Series · final"]
        AL_BYE_01["bye"]:::nodeBye
        AL_WILD_CARD_04_05["Best of 3<br/><b>Yankees</b> def. Red Sox 2-0<br/>G1 · Tue 9/29 · NYY 9-0<br/>G2 · Wed 9/30 · NYY 9-2"]:::nodeWildCardSeries
        AL_BYE_02["bye"]:::nodeBye
        AL_WILD_CARD_03_06["Best of 3<br/><b>White Sox</b> def. Astros 2-0<br/>G1 · Tue 9/29 · CWS 6-3<br/>G2 · Wed 9/30 · CWS 7-3"]:::nodeWildCardSeries
      end

      %% Stage 4: ALDS, best of 5 (in progress). First to 3 wins.
      %% Fixed bracket: seed 1 faces the 4/5 winner; seed 2
      %% faces the 3/6 winner. Higher seed hosts G1, G2, G5.
      subgraph SG_AL_DIVISION_SERIES["Division Series"]
        AL_DIVISION_SERIES_01["Best of 5<br/>Rays vs Yankees · TB leads 1-0<br/>G1 · Sat 10/3 · TB 1-0<br/>G2 · Mon 10/5 · @TB<br/>G3 · Wed 10/7 · @NYY<br/>G4* · Thu 10/8 · @NYY<br/>G5* · Sat 10/10 · @TB"]:::nodeDivisionSeries
        AL_DIVISION_SERIES_02["Best of 5<br/>Guardians vs White Sox · CWS leads 1-0<br/>G1 · Sat 10/3 · CWS 3-0<br/>G2 · Mon 10/5 · @CLE<br/>G3 · Wed 10/7 · @CWS<br/>G4* · Thu 10/8 · @CWS<br/>G5* · Sat 10/10 · @CLE"]:::nodeDivisionSeries
      end

      %% Stage 5: ALCS, best of 7. First to 4 wins takes the
      %% AL pennant. 2-3-2 format: higher seed hosts G1, G2,
      %% G6, G7. Replace "@Hi"/"@Lo" with team codes once the
      %% matchup is set.
      AL_CHAMPIONSHIP["ALCS · Best of 7<br/>TB/NYY vs CLE/CWS<br/>G1 · Mon 10/12 · @Hi<br/>G2 · Tue 10/13 · @Hi<br/>G3 · Thu 10/15 · @Lo<br/>G4 · Fri 10/16 · @Lo<br/>G5* · Sat 10/17 · @Lo<br/>G6* · Mon 10/19 · @Hi<br/>G7* · Tue 10/20 · @Hi"]:::nodeLeagueChampionship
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
        NL_SEED_01["1 · Brewers 103-59"]:::nodeDivisionWinner
        NL_SEED_02["2 · Dodgers 100-62"]:::nodeDivisionWinner
        NL_SEED_03["3 · Braves 94-68"]:::nodeDivisionWinner
        NL_SEED_04_05["4 · Padres 91-71<br/>5 · Cubs 89-73 · out"]:::nodeWildCard
        NL_SEED_06["6 · Phillies 88-74<br/>out"]:::nodeWildCard
      end

      %% Stage 3: Wild Card Series, best of 3 (complete).
      %% Braves-Phillies was the only series to need Game 3.
      subgraph SG_NL_WILD_CARD["Wild Card Series · final"]
        NL_BYE_01["bye"]:::nodeBye
        NL_WILD_CARD_04_05["Best of 3<br/><b>Padres</b> def. Cubs 2-0<br/>G1 · Tue 9/29 · SD 8-0<br/>G2 · Wed 9/30 · SD 4-1"]:::nodeWildCardSeries
        NL_BYE_02["bye"]:::nodeBye
        NL_WILD_CARD_03_06["Best of 3<br/><b>Braves</b> def. Phillies 2-1<br/>G1 · Tue 9/29 · ATL 5-3<br/>G2 · Wed 9/30 · PHI 4-3 (10)<br/>G3 · Thu 10/1 · ATL 6-2"]:::nodeWildCardSeries
      end

      %% Stage 4: NLDS, best of 5 (in progress).
      subgraph SG_NL_DIVISION_SERIES["Division Series"]
        NL_DIVISION_SERIES_01["Best of 5<br/>Brewers vs Padres · MIL leads 1-0<br/>G1 · Sat 10/3 · MIL 3-2<br/>G2 · Sun 10/4 · @MIL<br/>G3 · Tue 10/6 · @SD<br/>G4* · Wed 10/7 · @SD<br/>G5* · Fri 10/9 · @MIL"]:::nodeDivisionSeries
        NL_DIVISION_SERIES_02["Best of 5<br/>Dodgers vs Braves · LAD leads 1-0<br/>G1 · Sat 10/3 · LAD 5-3<br/>G2 · Sun 10/4 · @LAD<br/>G3 · Tue 10/6 · @ATL<br/>G4* · Wed 10/7 · @ATL<br/>G5* · Fri 10/9 · @LAD"]:::nodeDivisionSeries
      end

      %% Stage 5: NLCS, best of 7. 2-3-2 format: higher seed
      %% hosts G1, G2, G6, G7.
      NL_CHAMPIONSHIP["NLCS · Best of 7<br/>MIL/SD vs LAD/ATL<br/>G1 · Sun 10/11 · @Hi<br/>G2 · Mon 10/12 · @Hi<br/>G3 · Wed 10/14 · @Lo<br/>G4 · Thu 10/15 · @Lo<br/>G5* · Fri 10/16 · @Lo<br/>G6* · Sun 10/18 · @Hi<br/>G7* · Mon 10/19 · @Hi"]:::nodeLeagueChampionship
    end

    %% Final stage: the two pennant winners meet. Best of 7.
    %% The team with the better regular-season record hosts
    %% G1, G2, G6, G7 ("@Hi").
    WORLD_SERIES["World Series · Best of 7<br/>AL champ vs NL champ<br/>G1 · Fri 10/23 · @Hi<br/>G2 · Sat 10/24 · @Hi<br/>G3 · Mon 10/26 · @Lo<br/>G4 · Tue 10/27 · @Lo<br/>G5* · Wed 10/28 · @Lo<br/>G6* · Fri 10/30 · @Hi<br/>G7* · Sat 10/31 · @Hi<br/>* if necessary"]:::nodeWorldSeries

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
    %% Seeds 1 and 2 pass through their bye ("---" has no
    %% arrowhead) and meet Wild Card winners in the
    %% Division Series.
    AL_SEED_01 --- AL_BYE_01
    AL_SEED_02 --- AL_BYE_02
    AL_BYE_01 & AL_WILD_CARD_04_05 --> AL_DIVISION_SERIES_01
    AL_BYE_02 & AL_WILD_CARD_03_06 --> AL_DIVISION_SERIES_02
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
    NL_SEED_01 --- NL_BYE_01
    NL_SEED_02 --- NL_BYE_02
    NL_BYE_01 & NL_WILD_CARD_04_05 --> NL_DIVISION_SERIES_01
    NL_BYE_02 & NL_WILD_CARD_03_06 --> NL_DIVISION_SERIES_02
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
    RULE_GAME_LINES["<b>Reading the game lines</b><br/>@XX = home team<br/>@Hi / @Lo = higher / lower seed<br/>(World Series: Hi = better record)<br/>* = if necessary"]:::nodeNote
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
  %% Dashed: a bye through the Wild Card Series.
  classDef nodeBye fill:white,stroke:silver,stroke-width:0.5px,stroke-dasharray:3 3,color:dimgray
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

Each game in the full bracket is a single line inside its series box. After a game, replace the scheduled line with the result (for example, change `G2 · Mon 10/5 · @TB` to `G2 · Mon 10/5 · TB 4-2`) and update the series status in both the diagram and the Division Series table. Remove unplayed "if necessary" games once a series ends. Replace the matchup placeholder in the next round (such as `TB/NYY`) with the advancing team. When the next-round matchup is set, replace `@Hi`/`@Lo` with the appropriate hosts. Mark an eliminated team "out" in its seed node. Update the snapshot cutoff at the top and the bracket's opening comment together; check dates against MLB if its schedule changes.

## Sources

- [MLB.com: 2026 postseason schedule and results](https://www.mlb.com/news/2026-mlb-playoff-and-world-series-schedule)
- [MLB.com: postseason bracket and latest games](https://www.mlb.com/postseason)
- [MLB.com: final 2026 standings](https://www.mlb.com/standings/2026)
- [MLB.com: postseason format](https://www.mlb.com/news/mlb-playoff-format-faq)
- [MLB.com: standings tiebreaker rules](https://www.mlb.com/news/mlb-playoff-tiebreaker-rules)
