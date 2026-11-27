#!/usr/bin/env python3
"""Recompute the Musers Space scoreboard from the contributions log.

Reads contributions.json (the append-only record of every scored
contribution), applies the point table from SCORING.md, and writes
scores.json and leaderboard.md.

Pure Python standard library, no network calls. Deterministic: the same
contributions.json always produces the same outputs. The last-updated stamp
is the latest contribution date in the log, never the wall clock.
"""

import json
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTRIBUTIONS = ROOT / "contributions.json"
SCORES = ROOT / "scores.json"
LEADERBOARD = ROOT / "leaderboard.md"

# Point table — must match SCORING.md exactly.
POINTS = {
    "setup_shared": 10,
    "discussion_post": 2,
    "helpful_answer": 5,
    "pr_opened": 5,
    "pr_merged": 10,
    "extra_shared": 10,
    "project_completed": 25,
    "research_given": 15,
}

# Which scoreboard category each action feeds.
CATEGORY = {
    "setup_shared": "packs_setup",
    "discussion_post": "discussions",
    "helpful_answer": "discussions",
    "pr_opened": "pull_requests",
    "pr_merged": "pull_requests",
    "extra_shared": "extra_work",
    "project_completed": "projects",
    "research_given": "research",
}

CATEGORIES = ["packs_setup", "discussions", "pull_requests", "extra_work", "research", "projects"]

# Rank tiers, highest threshold first. Must match SCORING.md exactly.
TIERS = [
    (300, "Legend of the Commons"),
    (150, "Musers Champion"),
    (75, "Rising Muser"),
    (25, "Apprentice"),
    (0, "New Muser"),
]

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def tier_for(total):
    for threshold, name in TIERS:
        if total >= threshold:
            return name
    return "New Muser"


def badges_for(action_counts, total):
    """Badges from the log alone. Must match BADGES.md exactly."""
    badges = []
    if sum(action_counts.values()) >= 1:
        badges.append("First Light")
    if action_counts.get("setup_shared", 0) >= 1:
        badges.append("Pack Builder")
    if action_counts.get("discussion_post", 0) + action_counts.get("helpful_answer", 0) >= 5:
        badges.append("Voice of the Commons")
    if action_counts.get("pr_merged", 0) >= 1:
        badges.append("Merge Master")
    if action_counts.get("project_completed", 0) >= 1:
        badges.append("Project Finisher")
    if total >= 150:
        badges.append("Champion's Laurel")
    return badges


def valid_date(value):
    if not isinstance(value, str) or not DATE_RE.match(value):
        return False
    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError:
        return False
    return True


def load_contributions():
    with open(CONTRIBUTIONS, encoding="utf-8") as f:
        records = json.load(f)
    if not isinstance(records, list):
        raise ValueError("contributions.json must hold a JSON array")
    for i, record in enumerate(records):
        if not isinstance(record, dict):
            raise ValueError(f"record {i}: must be an object")
        player = record.get("player")
        if not isinstance(player, str) or not player.strip():
            raise ValueError(f"record {i}: 'player' must be a non-empty string")
        action = record.get("action")
        if action not in POINTS:
            raise ValueError(f"record {i}: unknown action {action!r}")
        reference = record.get("reference")
        if not isinstance(reference, str) or not reference.strip():
            raise ValueError(f"record {i}: 'reference' must be a non-empty string")
        if not valid_date(record.get("date")):
            raise ValueError(f"record {i}: 'date' must be YYYY-MM-DD")
        if action == "project_completed":
            project = record.get("project")
            if not isinstance(project, str) or not project.strip():
                raise ValueError(f"record {i}: 'project' is required for project_completed")
    return records


def main():
    records = load_contributions()

    players = {}
    for record in records:
        player = record["player"]
        entry = players.setdefault(player, {
            "breakdown": {category: 0 for category in CATEGORIES},
            "action_counts": {},
            "first_date": record["date"],
            "projects": [],
        })
        points = POINTS[record["action"]]
        entry["breakdown"][CATEGORY[record["action"]]] += points
        entry["action_counts"][record["action"]] = entry["action_counts"].get(record["action"], 0) + 1
        if record["date"] < entry["first_date"]:
            entry["first_date"] = record["date"]
        if record["action"] == "project_completed":
            entry["projects"].append({
                "project": record["project"],
                "reference": record["reference"],
                "date": record["date"],
                "points": points,
            })

    ranked = []
    for player, entry in players.items():
        total = sum(entry["breakdown"].values())
        ranked.append({
            "player": player,
            "breakdown": entry["breakdown"],
            "total": total,
            "tier": tier_for(total),
            "badges": badges_for(entry["action_counts"], total),
            "projects": entry["projects"],
            "first_date": entry["first_date"],
        })
    # Highest total first; ties go to whoever got there first, then A-Z.
    ranked.sort(key=lambda p: (-p["total"], p["first_date"], p["player"]))

    last_updated = max((r["date"] for r in records), default=None)

    scores = {
        "generated_by": "scripts/update-scores.py — do not edit by hand; scores are computed from contributions.json",
        "last_updated": last_updated,
        "players": [
            {
                "rank": i + 1,
                "player": p["player"],
                "breakdown": p["breakdown"],
                "total": p["total"],
                "tier": p["tier"],
                "badges": p["badges"],
                "projects": p["projects"],
            }
            for i, p in enumerate(ranked)
        ],
    }
    with open(SCORES, "w", encoding="utf-8") as f:
        json.dump(scores, f, indent=2, ensure_ascii=False)
        f.write("\n")

    lines = []
    lines.append("# Musers leaderboard")
    lines.append("")
    if last_updated:
        lines.append(f"Last updated: {last_updated} — computed from `contributions.json` by `scripts/update-scores.py`.")
    else:
        lines.append("No contributions recorded yet — the board is empty.")
    lines.append("How to climb: see [SCORING.md](SCORING.md). Badges: see [BADGES.md](BADGES.md).")
    lines.append("")
    lines.append("| Rank | Player | Packs | Discussions | PRs | Extra | Research | Projects | Total | Badges |")
    lines.append("|---:|---|---:|---:|---:|---:|---:|---:|---:|---|")
    for i, p in enumerate(ranked):
        b = p["breakdown"]
        badges = ", ".join(p["badges"]) if p["badges"] else "—"
        lines.append(
            f"| {i + 1} | {p['player']} | {b['packs_setup']} | {b['discussions']} | "
            f"{b['pull_requests']} | {b['extra_work']} | {b['research']} | {b['projects']} | "
            f"{p['total']} | {badges} |"
        )
    if not ranked:
        lines.append("| — | *No players yet — be the first to climb.* | — | — | — | — | — | — | — | — |")
    lines.append("")
    lines.append("Tiers: New Muser (0–24) · Apprentice (25–74) · Rising Muser (75–149) · Musers Champion (150–299) · Legend of the Commons (300+).")
    lines.append("")
    with open(LEADERBOARD, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"Updated {SCORES.name} and {LEADERBOARD.name}: {len(ranked)} player(s), last updated {last_updated}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
