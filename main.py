"""Write a reusable cold email formula to /output/entry.txt."""

import os

ENTRY = """SUBJECT — pick one:
1. {{firstName}}, {{pain}} at {{company}}?
2. {{result}} without {{oldWay}}?
3. Saw {{trigger}} — worth a look?
4. {{company}}: {{metric}} less {{pain}}?

EMAIL:
Hi {{firstName}} — saw {{trigger: launch, hire, or post}} at {{company}}. Most {{role}}s we meet lose {{cost, e.g. "6 hours"}} a week to {{pain}}.

{{product}} fixes that by {{mechanism in 5 words}}, so teams like {{peer/customer}} {{proof, e.g. "cut reporting time 32% in 6 weeks"}}. No rip-and-replace: it plugs into {{tool they already use}}.

Open to a 15-minute look this week? Reply "yes" and I'll send two times that fit your calendar.

— {{yourName}}, {{title}}

FOLLOW-UP (send after 3 business days):
Hi {{firstName}} — one number before I close the loop: {{peer}} {{proof}}. If {{pain}} still costs {{company}} {{cost}} a week, reply "yes" and I'll show you how in 15 minutes; "not now" works too."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
