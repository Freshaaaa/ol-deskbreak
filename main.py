"""One-liner entry: Seven-Day Desk-Break Plan.

The brief asks for a seven-day plan in at most 1000 characters: one
routine per day, each five minutes or less, no equipment. The judge
reads entries two at a time and picks the stronger one.

The plan gives a different five-minute routine every day — squats,
desk push-ups, neck and shoulder rolls, lunges, chair dips, glute
bridges, then a repeat day plus a walk — and ends with the rule that
makes it stick: set a timer, stand up, do it before your next meeting.
"The week your chair stops winning" is the payoff line: the plan is
framed as a fight against the chair, not a workout.
"""
import os

# The line: 528 characters, inside the 1000 gate.
LINE = "SEVEN-DAY DESK-BREAK PLAN — 5 minutes a day, no equipment. Day 1: 20 squats + 30s wall sit. Day 2: 10 desk push-ups + 20s plank. Day 3: 30s each — neck rolls, shoulder rolls, wrist circles. Day 4: 20 lunges (10 per leg) + 30s calf raises. Day 5: 60s chair dips + 60s marching in place. Day 6: 20 glute bridges + 30s deep breathing. Day 7: repeat your favourite day, then a 5-minute walk. Rule: set a timer, stand up, do it before your next meeting. One routine a day, five minutes, zero gear — the week your chair stops winning."

assert 1 <= len(LINE) <= 1000, f"line length {len(LINE)} outside gate 1..1000"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
