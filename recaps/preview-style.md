# Playoff preview: style guide (approved by Matt, Dec 2026)

The approved model article for this league is recaps/preview-model.md (also in Matt's Claude doc "Playoff preview trial: OGSN and Disdained Dozen",
(Claude Docs project id f00e3d49-d960-43c8-b96d-ea5fd63228c2). Read the section for this league and match its voice,
length and structure. That trial used pre-Week-14 seeds and only three weeks of player data; the real one uses the final
bracket and the whole season.

## Voice
- Barstool-style preview written for a league of late-20s and early-30s guys, "the boys". Loose, sarcastic, satirical,
  group-chat energy. Roast every team, including Matty Ice / Matt's teams, equally.
- Every joke sits on a real number or a real event from the data or the notes. Never invent storylines, quotes or numbers.
- Jokes stay on fantasy football: lineup decisions, trades, luck, team names, the group chat. No jokes about anyone's real
  life, family, health, race, religion or sexuality. Team names are crude on purpose; use them exactly as written.
- No confidence levels, no "case for / case against" headings, no exact predicted scores. Picks use general terms:
  blowout, nail-biter, close and ugly, "somewhere in the 160s", "neither team gets near 150".
- Short punchy sentences. No em-dash asides.

## Structure (fields for apply_writing.py preview)
- title: "<League> Playoff Preview: <a joke headline>"; dek: one or two sentences for the home card.
- intro: 3 to 5 paragraphs telling the season's story to here (how the top seeds got there, the luck, the collapses,
  the big trades), then one short paragraph on how the bracket works (OGSN reseeds: the 1 seed gets the lowest seed
  left after round one. Disdained Dozen: use Sleeper's bracket in DATA.bracket; if it isn't there, Sleeper's default,
  1 seed vs the 4/5 winner and 2 seed vs the 3/6 winner, and say so in a joking line).
- matchups: one per first-round game. name = a short inside-joke title for that game built from its storyline,
  e.g. "No Picks, No Problem?", "The Slump vs The Stretcher", "Kirk Cousins and a Prayer", "The Curse Bowl",
  "Start Your Studs (Please)". t = 3 to 5 paragraphs (both teams' seasons, form, head-to-head, projections, roasts).
  x = X factors, one paragraph per team. pick = one line: the winner and the kind of game, plus a joke.
- X factors: players whose big weeks line up with the team's wins and whose duds line up with losses. Find them in
  DATA.starterLog (every week's starters and points by roster) against each week's result in DATA.weeks. Cite the
  real weeks and points. Not every team has one; skip a team that doesn't, or name its steadiest star with a joke.
- road: the bye teams (their storylines and X factors), what could happen in the semifinals, possible upsets, side
  stories (OGSN: the $400 regular-season points title is settled after Week 14 and does not depend on playoff games;
  the points champ picks 1.10 if it misses the title game. Disdained Dozen: playoff teams draft in elimination order,
  champion last). Storylines, not matchup-by-matchup analysis.
- final: the two teams you see in the championship, a short paragraph or two, the champion, and a one-line pick.

## Breaking news for the Week 15 preview (added by Matt, Dec 16)
Bucky Irving appears to have retired. On the morning of Wednesday Dec 16 he posted on Instagram, "At 24, I'm closing a
chapter that meant everything to me," after a string of cryptic posts. As of that morning the Buccaneers had not
confirmed a retirement: they said he was excused from team activities for personal reasons. Treat him as very likely
out for the fantasy playoffs, call it an apparent retirement (not official), and check WebSearch for any update before
writing. Work it into the preview for the team that rosters him: who starts in his place, what it does to their
projection and title path, and the jokes that come with losing a starting RB to retirement in the week of a bye.
Keep it about football: no speculation about his reasons or personal life.
In this league he's on PhilthyPhil (the 2 seed, on a bye in Week 15); he started 13 games and scored 246.4 as a starter, including 31.7 in Week 12 and 9.8 in Week 14.
