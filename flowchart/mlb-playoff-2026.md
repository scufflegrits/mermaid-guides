# MLB Playoffs 2026: Structure, Rules and Bracket

*Last updated Sunday, Oct. 4, 2026. Results through Division Series Game 1; NLDS Game 2 (Padres at Brewers) in progress.*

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
%% ============================================================
%% MLB PLAYOFF BRACKET, ONE LEAGUE (HIGH-LEVEL VIEW)
%% Six seeds enter; the AL and NL each run this bracket.
%% ============================================================
flowchart LR

  %% Seeds: purple = division winners, teal = wild cards.
  %% Order is chosen so each seed sits next to its opponent.
  subgraph SEEDS["Seeds"]
    S1["Seed 1<br/>Division winner"]:::win
    S4["Seed 4<br/>Wild card"]:::wc
    S5["Seed 5<br/>Wild card"]:::wc
    S2["Seed 2<br/>Division winner"]:::win
    S3["Seed 3<br/>Division winner"]:::win
    S6["Seed 6<br/>Wild card"]:::wc
  end

  %% Round 1: seeds 3-6 play; seeds 1 and 2 have a bye.
  subgraph R1["Wild Card Series"]
    WC45["4 hosts 5<br/>Best of 3"]:::wcs
    WC36["3 hosts 6<br/>Best of 3"]:::wcs
  end

  %% Round 2: fixed bracket, no reseeding.
  subgraph R2["Division Series"]
    DS1["1 vs 4/5 winner<br/>Best of 5"]:::ds
    DS2["2 vs 3/6 winner<br/>Best of 5"]:::ds
  end

  %% Round 3: the pennant.
  LCS["League Championship<br/>Best of 7"]:::lcs

  %% Round 4: against the other league's champion.
  WS["World Series<br/>Best of 7<br/>vs other league's champ"]:::ws

  %% Seeds 1 and 2 skip straight to the Division Series.
  S4 & S5 --> WC45
  S3 & S6 --> WC36
  S1 -- "bye" --> DS1
  WC45 --> DS1
  S2 -- "bye" --> DS2
  WC36 --> DS2
  DS1 & DS2 --> LCS
  LCS --> WS

  %% Styles (named CSS colors, same palette as the full diagram).
  classDef win fill:lavender,stroke:slateblue,stroke-width:0.5px,color:darkslateblue
  classDef wc fill:honeydew,stroke:teal,stroke-width:0.5px,color:darkslategray
  classDef wcs fill:lavenderblush,stroke:palevioletred,stroke-width:0.5px,color:mediumvioletred
  classDef ds fill:whitesmoke,stroke:dimgray,stroke-width:0.5px,color:black
  classDef lcs fill:aliceblue,stroke:steelblue,stroke-width:0.5px,color:midnightblue
  classDef ws fill:cornsilk,stroke:darkgoldenrod,stroke-width:0.5px,color:saddlebrown
  classDef stage fill:none,stroke:silver,stroke-width:0.5px
  class SEEDS,R1,R2 stage
```

## The 2026 field

**American League.** The Rays (98-64) and Guardians (85-77) earned the byes as the top two seeds, and the Astros (81-81) took the third seed as AL West champions. The wild cards were the Yankees (93-68), Red Sox (87-75) and White Sox (84-78).

**National League.** The Brewers (103-59) and Dodgers (100-62) earned the byes, and the Braves (94-68) took the third seed as NL East champions. The wild cards were the Padres (91-71), Cubs (89-73) and Phillies (88-74). The D-backs (86-76) missed the last spot by two games.

**Wild Card Series results.** The Yankees swept the Red Sox, the White Sox swept the Astros and the Padres swept the Cubs, all 2-0. The Braves beat the Phillies 2-1 in the only series to need a third game.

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

This diagram follows each league from final standings through seeding and every round to the World Series. Each series box lists every game, played or scheduled.

**Reading the game lines:**

| Example                  | Meaning                                                      |
| ------------------------ | ------------------------------------------------------------ |
| `G1 · Sat 10/3 · TB 1-0` | Played: winner and score                                     |
| `G2 · Mon 10/5 · @TB`    | Upcoming: `@` marks the home team                            |
| `G4* · Thu 10/8 · @NYY`  | Played only if necessary                                     |
| `@Hi` / `@Lo`            | Higher / lower seed hosts (World Series: Hi = better record) |

```mermaid
%% ============================================================
%% 2026 MLB POSTSEASON: FROM REGULAR SEASON TO WORLD SERIES
%% Populated with final 2026 regular-season records.
%% Updated Sunday, Oct. 4, 2026: Wild Card Series final,
%% Division Series Game 1 final, NLDS Game 2 in progress.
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
  %% MAIN: invisible wrapper around the whole bracket.
  %% Its label is a single space (" ") so no title shows, and
  %% the "wrapper" class at the bottom hides its border.
  %% "direction LR" makes the bracket read left to right.
  %% ----------------------------------------------------------
  subgraph MAIN[" "]
    direction LR

    %% ========================================================
    %% AMERICAN LEAGUE
    %% Node IDs start with "A"; National League IDs use "N".
    %% ========================================================
    subgraph AL["American League"]

      %% Stage 1: final division standings, best to worst.
      %% <b> marks the division winner; "WC" marks wild cards.
      %% <br/> is a line break inside a node label.
      subgraph ALRS["2026 final standings"]
        AE["<b>AL East</b><br/><b>Rays 98-64</b><br/>Yankees 93-68 · WC<br/>Red Sox 87-75 · WC<br/>Orioles 79-82<br/>Blue Jays 79-83"]:::div
        AC["<b>AL Central</b><br/><b>Guardians 85-77</b><br/>White Sox 84-78 · WC<br/>Twins 77-85<br/>Tigers 76-86<br/>Royals 69-93"]:::div
        AW["<b>AL West</b><br/><b>Astros 81-81</b><br/>Rangers 80-82<br/>Mariners 76-86<br/>Athletics 64-98<br/>Angels 62-100"]:::div
      end

      %% Stage 2: seeding.
      %% Division winners take seeds 1-3 by record, even when a
      %% wild card has a better record (Astros 81-81 is seeded
      %% above Yankees 93-68). "out" marks eliminated teams.
      subgraph ALSD["Seeding"]
        AWIN["Division winners<br/>Rays, Guardians, Astros"]:::win
        AREST["Best 3 of the rest<br/>Yankees, Red Sox, White Sox"]:::wc
        %% Seeds 1 and 2 got a bye past the Wild Card Series.
        AS1["1 · Rays 98-64<br/>bye"]:::win
        AS2["2 · Guardians 85-77<br/>bye"]:::win
        AS3["3 · Astros 81-81<br/>out"]:::win
        %% Seeds 4 and 5 share a node because they played each
        %% other.
        AS45["4 · Yankees 93-68<br/>5 · Red Sox 87-75 · out"]:::wc
        AS6["6 · White Sox 84-78"]:::wc
      end

      %% Stage 3: Wild Card Series, best of 3 (complete).
      %% First to 2 wins advances. <b> marks the winner.
      subgraph ALR1["Wild Card Series · final"]
        AWC45["Best of 3<br/><b>Yankees</b> def. Red Sox 2-0<br/>G1 · Tue 9/29 · NYY 9-0<br/>G2 · Wed 9/30 · NYY 9-2"]:::wcs
        AWC36["Best of 3<br/><b>White Sox</b> def. Astros 2-0<br/>G1 · Tue 9/29 · CWS 6-3<br/>G2 · Wed 9/30 · CWS 7-3"]:::wcs
      end

      %% Stage 4: ALDS, best of 5 (in progress). First to 3 wins.
      %% Fixed bracket: seed 1 faces the 4/5 winner; seed 2
      %% faces the 3/6 winner. Higher seed hosts G1, G2, G5.
      subgraph ALDS["Division Series"]
        AD1["Best of 5<br/>Rays vs Yankees · TB leads 1-0<br/>G1 · Sat 10/3 · TB 1-0<br/>G2 · Mon 10/5 · @TB<br/>G3 · Wed 10/7 · @NYY<br/>G4* · Thu 10/8 · @NYY<br/>G5* · Sat 10/10 · @TB"]:::ds
        AD2["Best of 5<br/>Guardians vs White Sox · CWS leads 1-0<br/>G1 · Sat 10/3 · CWS 3-0<br/>G2 · Mon 10/5 · @CLE<br/>G3 · Wed 10/7 · @CWS<br/>G4* · Thu 10/8 · @CWS<br/>G5* · Sat 10/10 · @CLE"]:::ds
      end

      %% Stage 5: ALCS, best of 7. First to 4 wins takes the
      %% AL pennant. 2-3-2 format: higher seed hosts G1, G2,
      %% G6, G7. Replace "@Hi"/"@Lo" with team codes once the
      %% matchup is set.
      ACS["ALCS · Best of 7<br/>TB/NYY vs CLE/CWS<br/>G1 · Mon 10/12 · @Hi<br/>G2 · Tue 10/13 · @Hi<br/>G3 · Thu 10/15 · @Lo<br/>G4 · Fri 10/16 · @Lo<br/>G5* · Sat 10/17 · @Lo<br/>G6* · Mon 10/19 · @Hi<br/>G7* · Tue 10/20 · @Hi"]:::lcs
    end

    %% ========================================================
    %% NATIONAL LEAGUE (same structure as the AL)
    %% ========================================================
    subgraph NL["National League"]

      %% Stage 1: final division standings.
      subgraph NLRS["2026 final standings"]
        NE["<b>NL East</b><br/><b>Braves 94-68</b><br/>Phillies 88-74 · WC<br/>Marlins 80-82<br/>Nationals 77-85<br/>Mets 74-88"]:::div
        NC["<b>NL Central</b><br/><b>Brewers 103-59</b><br/>Cubs 89-73 · WC<br/>Pirates 82-80<br/>Cardinals 77-85<br/>Reds 75-87"]:::div
        NW["<b>NL West</b><br/><b>Dodgers 100-62</b><br/>Padres 91-71 · WC<br/>D-backs 86-76<br/>Giants 65-97<br/>Rockies 58-104"]:::div
      end

      %% Stage 2: seeding. The D-backs (86-76) finished
      %% two games behind the Phillies for the last spot.
      subgraph NLSD["Seeding"]
        NWIN["Division winners<br/>Brewers, Dodgers, Braves"]:::win
        NREST["Best 3 of the rest<br/>Padres, Cubs, Phillies"]:::wc
        NS1["1 · Brewers 103-59<br/>bye"]:::win
        NS2["2 · Dodgers 100-62<br/>bye"]:::win
        NS3["3 · Braves 94-68"]:::win
        NS45["4 · Padres 91-71<br/>5 · Cubs 89-73 · out"]:::wc
        NS6["6 · Phillies 88-74<br/>out"]:::wc
      end

      %% Stage 3: Wild Card Series, best of 3 (complete).
      %% Braves-Phillies was the only series to need Game 3.
      subgraph NLR1["Wild Card Series · final"]
        NWC45["Best of 3<br/><b>Padres</b> def. Cubs 2-0<br/>G1 · Tue 9/29 · SD 8-0<br/>G2 · Wed 9/30 · SD 4-1"]:::wcs
        NWC36["Best of 3<br/><b>Braves</b> def. Phillies 2-1<br/>G1 · Tue 9/29 · ATL 5-3<br/>G2 · Wed 9/30 · PHI 4-3 (10)<br/>G3 · Thu 10/1 · ATL 6-2"]:::wcs
      end

      %% Stage 4: NLDS, best of 5 (in progress).
      subgraph NLDS["Division Series"]
        ND1["Best of 5<br/>Brewers vs Padres · MIL leads 1-0<br/>G1 · Sat 10/3 · MIL 3-2<br/>G2 · Sun 10/4 · @MIL · live<br/>G3 · Tue 10/6 · @SD<br/>G4* · Wed 10/7 · @SD<br/>G5* · Fri 10/9 · @MIL"]:::ds
        ND2["Best of 5<br/>Dodgers vs Braves · LAD leads 1-0<br/>G1 · Sat 10/3 · LAD 5-3<br/>G2 · Sun 10/4 · @LAD<br/>G3 · Tue 10/6 · @ATL<br/>G4* · Wed 10/7 · @ATL<br/>G5* · Fri 10/9 · @LAD"]:::ds
      end

      %% Stage 5: NLCS, best of 7. 2-3-2 format: higher seed
      %% hosts G1, G2, G6, G7.
      NCS["NLCS · Best of 7<br/>MIL/SD vs LAD/ATL<br/>G1 · Sun 10/11 · @Hi<br/>G2 · Mon 10/12 · @Hi<br/>G3 · Wed 10/14 · @Lo<br/>G4 · Thu 10/15 · @Lo<br/>G5* · Fri 10/16 · @Lo<br/>G6* · Sun 10/18 · @Hi<br/>G7* · Mon 10/19 · @Hi"]:::lcs
    end

    %% Final stage: the two pennant winners meet. Best of 7.
    %% The team with the better regular-season record hosts
    %% G1, G2, G6, G7 ("@Hi").
    WS["World Series · Best of 7<br/>AL champ vs NL champ<br/>G1 · Fri 10/23 · @Hi<br/>G2 · Sat 10/24 · @Hi<br/>G3 · Mon 10/26 · @Lo<br/>G4 · Tue 10/27 · @Lo<br/>G5* · Wed 10/28 · @Lo<br/>G6* · Fri 10/30 · @Hi<br/>G7* · Sat 10/31 · @Hi<br/>* if necessary"]:::ws

    %% --------------------------------------------------------
    %% EDGES: AMERICAN LEAGUE
    %% "A & B --> C & D" links every left node to every right
    %% node.
    %% --------------------------------------------------------
    %% Each division feeds a winner and wild card candidates.
    AE & AC & AW --> AWIN & AREST
    %% Winners are ranked into seeds 1-3.
    AWIN --> AS1 & AS2 & AS3
    %% The top 3 remaining records become seeds 4-6.
    AREST --> AS45 & AS6
    %% Wild Card Series matchups.
    AS45 --> AWC45
    AS3 & AS6 --> AWC36
    %% Byes meet Wild Card winners in the Division Series.
    AS1 & AWC45 --> AD1
    AS2 & AWC36 --> AD2
    %% Division Series winners play for the pennant.
    AD1 & AD2 --> ACS

    %% --------------------------------------------------------
    %% EDGES: NATIONAL LEAGUE (mirrors the AL)
    %% --------------------------------------------------------
    NE & NC & NW --> NWIN & NREST
    NWIN --> NS1 & NS2 & NS3
    NREST --> NS45 & NS6
    NS45 --> NWC45
    NS3 & NS6 --> NWC36
    NS1 & NWC45 --> ND1
    NS2 & NWC36 --> ND2
    ND1 & ND2 --> NCS

    %% Both pennant winners advance to the World Series.
    ACS & NCS --> WS
  end

  %% ----------------------------------------------------------
  %% RULES
  %% One card per round, colored to match that round in the
  %% bracket, plus neutral cards for context.
  %% ----------------------------------------------------------
  subgraph RULES["How the postseason works"]
    direction LR
    %% Round 1: seeds 3-6 play; seeds 1 and 2 rest.
    R1["<b>1. Wild Card Series</b><br/>Best of 3<br/>Seed 3 hosts 6, seed 4 hosts 5<br/>Seeds 1 and 2 get a bye<br/>Higher seed hosts every game"]:::wcs
    %% Round 2: MLB does not reseed, so matchups are fixed.
    R2["<b>2. Division Series</b><br/>Best of 5<br/>Seed 1 plays the 4/5 winner<br/>Seed 2 plays the 3/6 winner<br/>Fixed bracket, no reseeding"]:::ds
    %% Round 3: produces each league's pennant winner.
    R3["<b>3. League Championship</b><br/>Best of 7<br/>Decides the AL and<br/>NL champions"]:::lcs
    %% Round 4: the final.
    R4["<b>4. World Series</b><br/>Best of 7<br/>AL champion vs<br/>NL champion"]:::ws
    %% Context: why seeding and division titles matter.
    RW["<b>Why it matters</b><br/>A division title guarantees<br/>a spot and a top-3 seed<br/>A bye skips a short,<br/>high-variance series<br/>Any qualifier can still win it all"]:::note
    %% Context: how ties in the standings are resolved.
    RT["<b>Tiebreakers</b><br/>Standings ties are settled<br/>by formula, starting with<br/>head-to-head record<br/>No one-game playoff"]:::note
    %% Context: how to read the game lines in each series box.
    RK["<b>Reading the game lines</b><br/>@XX = home team<br/>@Hi / @Lo = higher / lower seed<br/>(World Series: Hi = better record)<br/>* = if necessary"]:::note
    %% Invisible links keep the cards in one row, in order.
    R1 ~~~ R2 ~~~ R3 ~~~ R4 ~~~ RW ~~~ RT ~~~ RK
  end

  %% ----------------------------------------------------------
  %% LEGEND
  %% One sample node per color class, so it always matches.
  %% ----------------------------------------------------------
  subgraph LEGEND["Legend"]
    direction LR
    L1["Division"]:::div
    L2["Division winner"]:::win
    L3["Wild card team"]:::wc
    L4["Wild Card Series"]:::wcs
    L5["Division Series"]:::ds
    L6["League Championship"]:::lcs
    L7["World Series"]:::ws
    %% "~~~" is an invisible link that keeps the legend in one
    %% row, in this order.
    L1 ~~~ L2 ~~~ L3 ~~~ L4 ~~~ L5 ~~~ L6 ~~~ L7
  end

  %% Invisible links that stack the three blocks in order:
  %% bracket on top, rules in the middle, legend at the bottom.
  MAIN ~~~ RULES ~~~ LEGEND

  %% ==========================================================
  %% STYLES (named CSS colors)
  %% Pale fill, stronger stroke, dark text from one family.
  %% ==========================================================
  %% Coral: divisions.
  classDef div fill:mistyrose,stroke:sienna,stroke-width:0.5px,color:maroon
  %% Purple: division winners and seeds 1-3.
  classDef win fill:lavender,stroke:slateblue,stroke-width:0.5px,color:darkslateblue
  %% Teal: wild card teams and seeds 4-6.
  classDef wc fill:honeydew,stroke:teal,stroke-width:0.5px,color:darkslategray
  %% Pink: Wild Card Series games.
  classDef wcs fill:lavenderblush,stroke:palevioletred,stroke-width:0.5px,color:mediumvioletred
  %% Gray: Division Series.
  classDef ds fill:whitesmoke,stroke:dimgray,stroke-width:0.5px,color:black
  %% Blue: League Championship Series.
  classDef lcs fill:aliceblue,stroke:steelblue,stroke-width:0.5px,color:midnightblue
  %% Gold: World Series.
  classDef ws fill:cornsilk,stroke:darkgoldenrod,stroke-width:0.5px,color:saddlebrown
  %% Neutral: context cards in the rules section.
  classDef note fill:white,stroke:silver,stroke-width:0.5px,color:black

  %% Container styles.
  %% Dashed outline around each league.
  classDef league fill:none,stroke:gray,stroke-width:1px,stroke-dasharray:5 4
  %% Thin outline around each stage.
  classDef stage fill:none,stroke:silver,stroke-width:0.5px
  %% Thin outline around the rules and legend blocks.
  classDef legendbox fill:none,stroke:gray,stroke-width:0.5px
  %% Invisible MAIN wrapper.
  classDef wrapper fill:none,stroke:none

  %% Subgraphs are styled with "class" (":::" only works on
  %% nodes).
  class AL,NL league
  class ALRS,ALSD,ALR1,ALDS,NLRS,NLSD,NLR1,NLDS stage
  class RULES,LEGEND legendbox
  class MAIN wrapper
```

## Updating this document

Each game in the full bracket is a single line inside its series box. After a game, replace the upcoming line with the result (for example, change `G2 · Mon 10/5 · @TB` to `G2 · Mon 10/5 · TB 4-2`) and update the series status line. Delete any "if necessary" games that aren't played. When a series ends, replace the placeholder in the next round (such as `TB/NYY`) with the winner, and swap `@Hi`/`@Lo` for team codes once the matchup is set. Also refresh the "Last updated" line at the top.

## Sources

- [MLB.com: 2026 postseason schedule, results and how to watch](https://www.mlb.com/news/2026-mlb-playoff-and-world-series-schedule)
- [MLB.com postseason hub](https://www.mlb.com/postseason)
- [Baseball Nut: standings and live bracket](https://baseballnut.app/standings)
