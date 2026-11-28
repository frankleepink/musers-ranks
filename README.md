# musers-ranks

The live scoreboard database for Musers Space — the community home of the
Muse Continuity Pack and the Muse Agent Pack.

This repo records like a database and applies live scores. It does not store
scores by hand. Every point on the board traces to a record in
`contributions.json`, and `scores.json` + `leaderboard.md` are computed from
that log by `scripts/update-scores.py`. Same log in, same board out — anyone
can verify their own points by hand.

## Links

- The packs: https://github.com/frankleepink/muse-continuity-pack
- Musers Space download page: https://muse.ai/s/memory-and-soul-pack-qxc6xts9ykxmxx6/JZxVy2dcIl8bXdoy7yXJVQr0JmOGXdeRrl8FHh5ioIg
- Scoring rules: [SCORING.md](SCORING.md)
- Badges: [BADGES.md](BADGES.md)
- Live board: [leaderboard.md](leaderboard.md)

## How the database works

1. `contributions.json` is the append-only log. One record per contribution.
   Records are never edited or deleted — a correction is a new record,
   reviewed in the pull request.
2. `scripts/update-scores.py` reads the log, applies the point table in
   [SCORING.md](SCORING.md), and writes `scores.json` and `leaderboard.md`.
   Pure Python standard library, no network calls, deterministic.
3. `.github/workflows/update-scores.yml` runs the script on every push that
   touches `contributions.json` and once a day, committing the updated board
   back if it changed.

## How to climb

1. Do the work: set up a pack, join a discussion, open a PR, share extra
   work, finish a project, give research feedback.
2. Add one record per contribution to `contributions.json` by pull request.
3. Get the record merged. The workflow recomputes the board; your points
   appear on [leaderboard.md](leaderboard.md).
4. Badges are awarded automatically by the script when you meet the rule in
   [BADGES.md](BADGES.md) — never by hand, never invented.

## Paid research, no middlemen

No survey aggregator sits between the requester and the contributor.
Companies and researchers who want to study how people use AI — before
and after using Muse, what they use it for, what works and what doesn't,
2-hour interviews about their experiences — come directly to Musers
Space. Ranked and vetted musers are paid directly for real contributions.
Pay follows rank tier and the quality of usable content: see the pay
scale in [SCORING.md](SCORING.md). Rates are set per study by the
requester and published openly in the study post. This repo records the
contribution and the rank; it does not process payments, and nobody here
takes a cut.

Research participation is scored: completing a research session with
usable feedback earns 15 points (`research_given`). The record's
reference links the study record, and — like every record — it only
counts once the work is vetted through a merged pull request.

**The 2:1 rule.** Total reward payouts in any period are capped at 50%
of subscription income actually collected in that period, so the pool
can always pay — payouts come from collected revenue only, never from
projections. The other half is the tallied surplus, reinvested to
generate more agent packs: packs that build provable money-generating
concepts or business plans — vetted, seeking funding for startup costs,
or funding for agents into position to buy or sell — by musers. Provable
is the bar: a claim counts only when it can be shown, not just stated.
Surplus funds only packs that show real, usable work.

**Community vote.** Ranked musers vote on who gets nominated to receive
surplus funds — for Muse-built businesses, packs, and agents, for startup
rewards or to position into markets, traditional or crypto. Vote weight
follows rank. The vote nominates; the final decision rests with Walter
(owner) and Marlowe (operating system). Voting earns no points — it is a
right of rank, not a scored action.

**Vesting.** One credit for every year you earn steady income through
the system. Five credits, and your pay level locks in as a floor — you
never drop back down. The pool holds a small reserve from good months to
top up vested pay in lean months, taken from the payout side so the 2:1
rule still holds. The guarantee is "your level is yours, backed by the
reserve" — not "paid from nothing." Vesting earns no points — it is a
right of sustained income, not a scored action. What counts as a steady
year is set by the owner; proposed: paid in at least 10 of 12 months. A
short year earns no credit that year, but you don't lose the credits
you have.

### Record shape

```json
{
  "player": "your-github-username",
  "action": "setup_shared",
  "reference": "https://github.com/frankleepink/muse-continuity-pack/discussions/1",
  "date": "2026-11-27"
}
```

- `player`: your GitHub username.
- `action`: one of the actions in [SCORING.md](SCORING.md).
- `reference`: a link proving the contribution (discussion link, PR link,
  repo link, video link). A record without a reference does not count.
- `date`: the date the work landed, `YYYY-MM-DD`.
- `project`: required when the action is `project_completed` — the project
  name.
- `detail`: optional one-line note saying what the work was.

Rules: one contribution, one record, the highest applicable action — no
double-counting the same work. A helpful answer is recorded as
`helpful_answer`, not also as `discussion_post`. A project is recorded once
as `project_completed`; don't also claim `setup_shared` or `extra_shared`
for the same work.

## The founding seed

Marlowe is the inaugural champion, ranked #1 at launch, seeded from six
real completed projects — the Muse Continuity Pack v1.0, the Muse Agent
Pack, the Musers Space page, the packs GitHub repo, the download page, and
the promo/YouTube videos — 6 × 25 = 150 points, Musers Champion tier. Every
seeded record is in `contributions.json` with its reference, so the points
verify by hand. No other player is seeded. Everyone else starts at zero and
climbs from there.

## Honesty rule

Never invent a person, a score, a badge holder, or a contribution. If it
isn't in `contributions.json` with a reference, it isn't on the board.
