NFL Playoff Bracket Simulator

Made this in a couple hours because I was bored, but it's kinda cool.

Simulates a standard 14-team NFL playoff bracket (7 seeds per conference) — wildcard round, divisional round, conference championships, and the Super Bowl. Win probabilities are based on team ratings (with a small home-field boost) run through an Elo-style formula, then it just rolls the dice.

## Run it
 
```bash
python bracket.py
```

That's it. It'll print out the full bracket with winners and crown a champion.

## Notes


Teams/records are hardcoded for now (get_afc_teams / get_nfc_teams), swap in your own.
Seeding and tiebreakers are a little janky — no real tiebreaker logic yet (tiebreaker() always just picks the higher seed).
Only works for exactly 7-team conferences right now.


Might clean it up later, might not.
