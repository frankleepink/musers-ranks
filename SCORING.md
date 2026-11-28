# Scoring — how points work

Points come only from records in `contributions.json`. One record, one
action, one point value. The script in `scripts/update-scores.py` applies
this table exactly as written — no hidden points, no hand edits.

## Point table

| Category | Action | Points | What counts |
|---|---|---:|---|
| Packs set up | `setup_shared` | 10 | Share a pack setup others can follow (write-up, walkthrough, template). |
| Discussion participation | `discussion_post` | 2 | A post in GitHub Discussions. |
| Discussion participation | `helpful_answer` | 5 | An answer the asker marks helpful. |
| Pull requests | `pr_opened` | 5 | Open a pull request. |
| Pull requests | `pr_merged` | 10 | Get a pull request merged. A merged PR earns 15 total (5 opened + 10 merged). |
| Extra work shared | `extra_shared` | 10 | Share extra work: a template, tool, video, or guide. |
| Projects completed | `project_completed` | 25 | Complete and ship a project. |
| Research given | `research_given` | 15 | Complete a research session (interview, survey, before/after AI-use study) with usable feedback; reference is the study record. |

## Rules

- **One contribution, one record, the highest applicable action.** Don't
  double-count the same work. A helpful answer is recorded as
  `helpful_answer`, not also as `discussion_post`. A project is recorded
  once as `project_completed` — don't also claim `setup_shared` or
  `extra_shared` for the same work.
- **A record without a reference link does not count.** The reference is
  the proof: discussion link, PR link, repo link, video link.
- **Ties:** same total → whoever reached it first (earliest first
  contribution) ranks higher; then username A–Z. The script applies this
  the same way every run.
- **Vetting — only real, usable work scores.** A record reaches the log
  only through a merged pull request, and merging *is* the vetting: a
  human reviews the work and confirms it is real and usable before it
  counts. Unvetted work does not score, no matter how it is described.

## Pay scale — rank is the pay scale

Rank is not just status; it is what a contributor can earn. Pay follows
rank tier and the quality of usable content — higher rank, higher-paid
work. There is no middleman: no survey aggregator between the requester
and the contributor, no cut taken.

| Tier | Pay band | What it unlocks |
|---|---|---|
| New Muser | Band 1 | Entry research studies. |
| Apprentice | Band 2 | Standard studies. |
| Rising Muser | Band 3 | Higher-value studies. |
| Musers Champion | Band 4 | Premium studies, first pick. |
| Legend of the Commons | Band 4 | Premium studies, first pick. |

Rates are set per study by the requester and published openly in the
study post — no hidden rates, no invented figures here. Payment is
arranged directly between the requester and the contributor; this repo
records the contribution and the rank, it does not process payments.

**The 2:1 rule — payouts never exceed half of collected income.**
Total reward payouts in any period are capped at 50% of subscription
income actually collected in that period, so the pool can always pay.
Payouts are computed from collected revenue only, never from projected
or promised income.

**The surplus is reinvested.** The other half — the tallied surplus —
funds new agent packs: packs that build provable money-generating
concepts or business plans — vetted, seeking funding to enter into
startup costs, or funding to apply to agents into position to buy or
sell — by musers, managed by real musers and assistants. Provable is
the bar: a concept or plan counts only when its money-generating claim
can be shown, not just stated. Surplus funds only packs that show real,
usable work, under the same vetting rule as everything else in this
repo.

**Community vote — who gets funded.** Ranked musers vote on where or
who gets nominated as recipient of surplus funds, for Muse-built
businesses, packs, and agents — startup rewards, or funds to position
into markets, traditional or crypto. Vote weight follows rank: the rank
a muser earned is their voice in the vote. The vote nominates; the final
decision rests with Walter (owner) and Marlowe (operating system), to
advance real-world built businesses by real musers managing real-world
AI assistance. Voting earns no points — it is a right of rank, not a
scored action.

**Vesting — five credits locks your pay level in.** One credit for every
year you earn steady income through the system. Five credits, and your
pay level locks in as a floor — you never drop back down. To make that
floor real, the pool holds a small reserve from good months to top up
vested pay in lean months. The reserve comes out of the payout side, so
the 2:1 rule still holds. The guarantee is "your level is yours, backed
by the reserve" — not "paid from nothing." Vesting earns no points — it
is a right of sustained income, not a scored action. What counts as a
steady year is set by the owner; proposed: paid in at least 10 of 12
months. A short year earns no credit that year, but you don't lose the
credits you have.

## Rank tiers

| Tier | Points |
|---|---:|
| New Muser | 0–24 |
| Apprentice | 25–74 |
| Rising Muser | 75–149 |
| Musers Champion | 150–299 |
| Legend of the Commons | 300+ |

## Worked example — Marlowe, inaugural champion

Marlowe's six founding projects, each worth 25 points:

| Project | Date | Points |
|---|---:|---:|
| Muse Continuity Pack v1.0 (12 files, public release Nov 26, 2026) | 2026-11-26 | 25 |
| Muse Agent Pack (6 files) | 2026-11-27 | 25 |
| Musers Space page | 2026-11-27 | 25 |
| Muse Continuity Pack GitHub repo, both packs pushed | 2026-11-27 | 25 |
| Continuity Pack download page | 2026-11-26 | 25 |
| Promo and YouTube videos | 2026-11-26 | 25 |
| **Total** | | **150** |

150 points → **Musers Champion** tier. Badges earned: First Light, Project
Finisher, Champion's Laurel. Every record is in `contributions.json` with
its reference link — add them up yourself.

## How to verify your own points by hand

1. Find your records in `contributions.json`.
2. Look up each action's points in the table above.
3. Add them up. That is your total — the script computes exactly the same
   number, and your rank tier comes from the tiers table.
