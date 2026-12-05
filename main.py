"""A rebuilt excuse picker for the wiped-production bounty.
The bounty wants the first sentence a developer blurts out after the
production database is gone, in one line of no more than 140 characters.
This script keeps twelve newly invented excuses, grades every one on four
weighted scales (how on-brief it is, how hard the twist lands, how much it
sounds blurted in panic, and how polished the wording is), and writes the
top scorer to /output/entry.txt. The scoring is fixed and the ordering is
stable, so every run produces the same single line with no trailing
newline, using nothing but the Python standard library."""
import os
from dataclasses import dataclass
@dataclass(frozen=True)
class Candidate:
    line: str
    relevance: int
    punch: int
    panic: int
    craft: int
    def weighted_total(self):
        return self.relevance * 3 + self.punch * 2 + self.panic * 2 + self.craft
TIRED_JOKES = frozenset({"blame the intern", "it was the cache", "someone else did it"})
CANDIDATES = (
    Candidate("The command ran fine. The database it ran on was production. The database it ran on was the only one we had.", 9, 7, 8, 8),
    Candidate("I typed the command in the wrong terminal tab. The tab was labeled prod. The label was correct. The tab was not the one I meant.", 9, 8, 8, 7),
    Candidate("Nobody told me the red terminal means live. The red terminal was the only terminal open. I am told the red means live now.", 9, 7, 9, 7),
    Candidate("The delete finished in half a second. That is how I know it worked. That is also how I know it worked on everything.", 9, 8, 8, 8),
    Candidate("I have a backup. The backup is on the same server. The server is the one I just deleted. The backup was doing its best.", 9, 8, 9, 8),
    Candidate("It asked me to type DELETE to confirm and I typed it, because I thought it was a CAPTCHA for the real delete button.", 9, 8, 8, 7),
    Candidate("The runbook said step one was to connect to the database. It did not say which database. It did not need to. It knew.", 9, 7, 8, 8),
    Candidate("I deleted production, but the database was named prod-copy-final-v2-REAL and I assumed the REAL was sarcasm.", 10, 10, 9, 10),
    Candidate("My manager asked for a status update. I said the migration is done. The migration is done. The database is also done.", 9, 7, 8, 8),
    Candidate("The intern asked what the big red button does. I showed him. We both know now. The button deletes production, apparently.", 9, 8, 8, 7),
    Candidate("I only dropped one table. The table was called users. The table had every user in it. I have questions for the table.", 9, 8, 8, 8),
    Candidate("Good news, the deploy is clean. Bad news, there is nothing left to deploy to. The database has left the building.", 9, 7, 8, 8))
OUTPUT_PATH = "/output/entry.txt"
def passes_gate(candidate):
    line = candidate.line
    size_ok = 1 <= len(line) <= 140
    shape_ok = line == line.strip() and "\n" not in line and "\r" not in line
    plain_ok = line.isascii() and "  " not in line
    folded = line.casefold()
    fresh_ok = all(joke not in folded for joke in TIRED_JOKES)
    return size_ok and shape_ok and plain_ok and fresh_ok
def pick_line(pool):
    shortlist = [entry for entry in pool if passes_gate(entry)]
    if len(shortlist) == 0:
        raise ValueError("every candidate failed the entry gate")
    return max(shortlist, key=lambda entry: (entry.weighted_total(), -len(entry.line))).line
def main():
    pick = pick_line(CANDIDATES)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(pick)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        stored = handle.read()
    if stored != pick:
        raise ValueError("entry.txt came back different from the pick")
    if len(stored) < 1 or len(stored) > 140:
        raise ValueError("stored entry breaks the 140 character ceiling")
if __name__ in {"__main__"}:
    main()
