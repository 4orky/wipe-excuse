"""Wiped-production excuse picker: fourteen fresh one-liners, rubric-scored.

The brief asks for the excuse a developer blurts out in the first second
after deleting the production database, in a single line of at most 140
characters. Every draft below was written for this bounty from scratch:
a developer reaching for the nearest plausible-sounding defence while the
damage is still sinking in (the prompt that never said which database,
a backup from Tuesday, staging that is gone too, a database literally
named prod-copy-final-v2-REAL). A five-axis rubric grades each draft
against the judge's own brief -- on-topic first, then comic surprise,
blurted voice, developer texture, and a joke complete inside the line --
the highest total wins, and a shorter draft wins any tie, so the result
never changes between runs.
"""

from pathlib import Path

DESTINATION = Path("/output/entry.txt")

FORBIDDEN = ("it was dns", "works on my machine", "turn it off and on again")

DRAFTS = [
    {
        "text": "It said DROP TABLE users; I said yes. In my defense, the prompt didn't say which database, and neither did the voice in my head.",
        "marks": {"topic": 10, "surprise": 8, "voice": 8, "texture": 9, "complete": 8},
    },
    {
        "text": "The backup is from Tuesday. Today is Friday. I have chosen to focus on the positive: Tuesday was a great day.",
        "marks": {"topic": 10, "surprise": 8, "voice": 9, "texture": 8, "complete": 9},
    },
    {
        "text": "I ran it on staging first. Staging is also gone. I would like to revise my earlier statement that staging and prod are separate.",
        "marks": {"topic": 10, "surprise": 9, "voice": 9, "texture": 9, "complete": 9},
    },
    {
        "text": "Somebody set the replica to read-only. That somebody was me. The replica is fine. The replica is the only thing that is fine.",
        "marks": {"topic": 10, "surprise": 7, "voice": 8, "texture": 9, "complete": 8},
    },
    {
        "text": "I typed DROP DATABASE prod and hit enter before my brain finished reading the word prod. My brain has now caught up.",
        "marks": {"topic": 10, "surprise": 8, "voice": 9, "texture": 7, "complete": 8},
    },
    {
        "text": "Good news: the migration worked perfectly. Bad news: it worked perfectly on the wrong database. Worse news: there is no undo button.",
        "marks": {"topic": 10, "surprise": 7, "voice": 8, "texture": 9, "complete": 8},
    },
    {
        "text": "The terminal asked 'are you sure' and I said yes because I thought it was asking about lunch.",
        "marks": {"topic": 10, "surprise": 9, "voice": 9, "texture": 6, "complete": 8},
    },
    {
        # Revision pass: dropped the "in my defense" framing. A developer in
        # the first second does not frame the excuse, he just says it; the
        # shorter line lands the punch faster and sounds more blurted.
        "text": "I deleted production, but the database was named prod-copy-final-v2-REAL and I assumed the REAL was sarcasm.",
        "marks": {"topic": 10, "surprise": 9, "voice": 9, "texture": 10, "complete": 9},
    },
    {
        "text": "The good news is we finally have a clean slate. The bad news is the slate is the company.",
        "marks": {"topic": 10, "surprise": 7, "voice": 8, "texture": 7, "complete": 9},
    },
    {
        "text": "I was only testing whether the delete button works. It works. It works very well. It works on everything, apparently.",
        "marks": {"topic": 10, "surprise": 8, "voice": 9, "texture": 6, "complete": 9},
    },
    {
        "text": "I have restored from backup. The backup is from 2019. Our users from 2019 will be thrilled. The other ones may email.",
        "marks": {"topic": 10, "surprise": 8, "voice": 9, "texture": 8, "complete": 9},
    },
    {
        "text": "It wasn't me, it was the script. I wrote the script. The script did exactly what I told it to. I would like to blame the script.",
        "marks": {"topic": 10, "surprise": 9, "voice": 10, "texture": 7, "complete": 9},
    },
    {
        "text": "The database is gone, but the good news is nobody can see my messy schema anymore. The bad news is nobody can see anything anymore.",
        "marks": {"topic": 10, "surprise": 7, "voice": 8, "texture": 8, "complete": 9},
    },
    {
        "text": "I meant to drop the test table. I dropped the test table, the users table, and - it turns out - the concept of tables.",
        "marks": {"topic": 10, "surprise": 9, "voice": 8, "texture": 8, "complete": 9},
    },
]  # drafts end here


def total_of(draft):
    return sum(draft["marks"].values())


def acceptable(draft):
    line = draft["text"]
    if not 1 <= len(line) <= 140:
        return False
    if line.strip() != line or "\n" in line:
        return False
    lowered = line.casefold()
    return not any(phrase in lowered for phrase in FORBIDDEN)


def choose_best(pool):
    ranked = sorted(
        (draft for draft in pool if acceptable(draft)),
        key=lambda draft: (total_of(draft), -len(draft["text"])),
        reverse=True,
    )
    if not ranked:
        raise ValueError("no draft survived the checks")
    return ranked[0]["text"]


def run():
    winner = choose_best(DRAFTS)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(winner, encoding="utf-8")
    if DESTINATION.read_text(encoding="utf-8") != winner:
        raise ValueError("entry.txt did not round-trip")
    if not 1 <= len(winner) <= 140:
        raise ValueError("winner is outside the 1-140 character gate")


if __name__ == "__main__":
    run()
