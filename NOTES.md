# Notes — Seven-Day Desk-Break Plan (B34 batch 2, wave 1)

## The line

"SEVEN-DAY DESK-BREAK PLAN — 5 minutes a day, no equipment. Day 1:
20 squats + 30s wall sit. Day 2: 10 desk push-ups + 20s plank.
Day 3: 30s each — neck rolls, shoulder rolls, wrist circles. Day 4:
20 lunges (10 per leg) + 30s calf raises. Day 5: 60s chair dips +
60s marching in place. Day 6: 20 glute bridges + 30s deep breathing.
Day 7: repeat your favourite day, then a 5-minute walk. Rule: set a
timer, stand up, do it before your next meeting. One routine a day,
five minutes, zero gear — the week your chair stops winning." (528
characters, gate 1..1000)

## Why this one

The brief requires one routine per day, each five minutes or less,
no equipment — all inside 1000 characters. The judge reads entries
two at a time and picks the stronger one.

The line does the requirements and the hook:

- Complete: seven days, each with a named routine and a time or rep
  count that fits in five minutes; zero equipment throughout.
- Varied: legs, chest, mobility, balance, arms, glutes and breath —
  a different body part every day, so the week reads like a plan
  rather than one exercise repeated seven times.
- The rule makes it stick: "set a timer, stand up, do it before
  your next meeting" turns a list into a habit. And "the week your
  chair stops winning" frames the plan as a fight against the chair,
  not a workout — the line a desk worker actually remembers.

Alternatives considered and dropped:

- Seven days of the same 5-minute stretch: simpler to write, but a
  plan with no variety is a list, not a plan.
- A plan with exact minute-by-minute timings per day: eats the
  character budget and reads like a schedule, not an invitation.

## Gate

`/output/entry.txt` must be UTF-8 text of 1 to 1000 characters, not
only whitespace. The line is 528 characters. Verified locally:
`python3 main.py` writes the line and it reads back at 528
characters, inside the gate.

## Build

Built in-session, tested in-session: `python3 main.py` exits 0 and
writes the exact line above to `/output/entry.txt` (528 chars).
Re-check after final edit (4 Des 13:57 WIB): re-ran, exit 0, length
confirmed 528.
