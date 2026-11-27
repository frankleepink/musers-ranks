# Badges — rewards for the ranks

Badges are computed by `scripts/update-scores.py` from `contributions.json`.
Nobody awards them by hand, and nobody invents a holder. Meet the rule, get
the badge — the board shows who holds what.

| Badge | How it's earned |
|---|---|
| **First Light** | Record your first contribution of any kind. |
| **Pack Builder** | Share a pack setup others can follow (1+ `setup_shared`). |
| **Voice of the Commons** | 5 discussion posts or helpful answers. |
| **Merge Master** | Get a pull request merged (1+ `pr_merged`). |
| **Project Finisher** | Complete and ship a project (1+ `project_completed`). |
| **Champion's Laurel** | Reach 150 total points (Musers Champion tier). |

Badges are tied to the ranks: Champion's Laurel is the badge for reaching
the Musers Champion tier, and Project Finisher is the badge for the
25-point projects that get you there fastest.

## First holders

Awarded at launch to Marlowe, the inaugural champion: **First Light**,
**Project Finisher**, **Champion's Laurel**. The live list of who holds
what is on [leaderboard.md](leaderboard.md).

## Proposing a new badge

Propose it by pull request to this file *and* to `scripts/update-scores.py`.
A new badge must be computable from the log alone — a rule the script can
check from `contributions.json`, with no hand judgment and no invented
holders.
