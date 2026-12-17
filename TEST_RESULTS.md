# Test results — umbrella-excuse

Competition: u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68
("The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in
the Rain"). Gate from RULES.txt: `/output/entry.txt` must be UTF-8
text of 1 to 280 characters, not only whitespace; the brief asks for
one funny English line in the umbrella's own voice, top 10 paid.

## Candidates drafted

Five one-liners were written and compared before choosing:

1. "I didn't vanish — a stranger grabbed me by mistake at the café,
   and she folds me gently instead of stabbing my tip into wet
   concrete, so I'm hers now."
2. "I left because every time it rained you opened me like a
   parachute in a hurricane and called my broken ribs character."
3. "I didn't run away; I was adopted by the wind, who at least lets
   me turn inside out without apologising for it."
4. "You left me in that taxi, so I took it as a sign: even the
   driver said I deserved someone who checks the back seat."
5. "Sorry, I saw my ex, a beach parasol, living large by the pool,
   and I had to go prove I could also ruin someone's day indoors."

Candidate 1 was chosen. It starts from the most recognisable
umbrella fate (taken by mistake at a café), keeps the umbrella
speaking the whole time, carries one concrete umbrella-specific
detail (the tip stabbed into wet concrete), and saves the twist for
the last four words: the umbrella was not lost, it chose a better
owner. Candidate 2 is vivid but the punchline is softer; 3 and 4
lean on familiar wind/taxi material; 5 is a longer setup for a
smaller payoff.

## Local gate check

Ran `python3 main.py` in the project directory:

- Output line printed exactly as candidate 1 above.
- `wrote 150 characters to /output/entry.txt`, exit code 0.
- `/output/entry.txt` verified afterwards: 154 bytes, 151 characters
  including the trailing newline, exactly 1 line, decodes as UTF-8.
- The program's own `check_line` returned no problems: non-empty,
  150 of 280 characters used, no embedded newline, UTF-8 encodable.
- Word count of the line: 30 words.

Result: the entry passes the local replica of the gate with 130
characters to spare, so length is not a risk; the contest is decided
by the pairwise judge, where the bet is on the café mix-up twist
plus the wet-concrete detail reading as original against a field
that likely leans on wind, taxis, and broken ribs.
