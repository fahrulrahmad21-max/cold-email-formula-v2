"""Cold email formula: fill the [brackets], send. Writes /output/entry.txt."""

SUBJECTS = """SUBJECT (pick 1):
- [Name], saw [Company]'s [launch/hire/post]
- Quick idea for [team] at [Company]
- [Pain point] - worth 2 minutes?
- How [similar company] fixed [pain]"""

OPENER = """Hi [Name],

Noticed [trigger: new role, funding, launch, hiring spree]. At that stage, [pain] usually starts costing [hours/revenue] every single week."""

PITCH = """[Product] helps [teams like yours] [outcome] without [common hassle]. [Peer company] saw [result] in [timeframe] - no rip-and-replace, setup takes [X minutes]."""

CTA = """Open to a 15-minute look this week? I'll bring one idea tailored to [Company], not a generic deck.

- [Your name], [Role]

PS: Wrong person? Point me to whoever owns [area] and I'll take it from there."""

FOLLOW_UP = """FOLLOW-UP (day 3, same thread):
[Name] - floating this up. If [pain] isn't a priority, reply 'later' and I'll close the loop. If it is, I can send a 3-line example for [Company] first. Either way, one word works."""

ENTRY = "\n\n".join([SUBJECTS, OPENER, PITCH, CTA, FOLLOW_UP])
assert 1 <= len(ENTRY) <= 1000, len(ENTRY)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
