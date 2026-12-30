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

## Semifinal and title-game previews (added Dec 23)
- Same voice and fields, plus "back": 2 to 4 paragraphs on how the last round went against the projections, including how
  our own picks did. The projected-vs-scored table is filled in from last week's facts file.
- "intro" is what changed since the last preview (new storylines), not the whole season again. "matchups" are this round's
  games. Don't repeat last week's jokes, and update every split (records when a player clears a number) through last week.
- Bucky Irving: report only whether he's expected to play. His absence is personal, so no jokes about it, and no riffing
  on the team name Buckys Therapist (formerly PhilthyPhil).
- Title game: the big one. Longer than the others, still joke-heavy, but it gives both finalists real props for how they
  got there. Use "sections" for each team's story and "after" for the day-by-day watch guide and the rooting guide for
  the ten teams that are out.
