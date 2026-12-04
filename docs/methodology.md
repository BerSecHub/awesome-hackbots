# How Awesome Hackbots is scored

The README is generated from [`data/projects.json`](../data/projects.json) by [`scripts/update_stats.py`](../scripts/update_stats.py). Edit the data or the script, then regenerate. Hand-edits to `README.md` are overwritten on the next run.

## What is a hackbot?

A **hackbot** is an automated system that uses AI (typically LLMs, often with tools, sandboxes, fuzzers, and traditional scanners) in a meaningful way to find and/or exploit vulnerabilities in real targets — bug-bounty programs, production apps, CTF challenges, or source code.

This list covers pentesting, bug bounty, recon, vulnerability discovery, exploitation, CTF solving, code auditing, LLM-guided fuzzing, and red-team operations, plus the surrounding ecosystem of benchmarks, MCP servers, papers, competitions, and writing.

It prioritizes **verified, notable, actively maintained** projects. Every GitHub entry was checked via the GitHub API; dead or 404 links are dropped.

## How to read an entry

Each project is one line:

**[Name](url)** - What it is. ★ 4.3 · 12.1k⭐

- **★ 4.3** is the 1.0–5.0 rating defined below.
- **12.1k⭐** is the GitHub star count from the last script run. Papers, companies, and events have no star count. A count shown as **n/a** was above 100,000 and is excluded from the rating (it is not credible adoption for this list).
- A word in front of the rating (`commercial`, `paper`, `event`, `open source`) appears only when that entry's type is unusual for its category.
- Notes longer than a couple of lines keep a short lead on the entry. The rest sits in a smaller footnote, or under **More detail**, **Real-world reports**, or **Full note**. Those blocks are the complete note from `projects.json`, including real-attack reports and advisories.
- Archived projects, and notes marked unmaintained or historical, are grouped in a collapsed block at the bottom of the category. They stay in the list.

## Entry types

| Type | Rated as | What it is |
|------|----------|------------|
| `open-source` | Stars + maintenance + prestige, base 0.5 | A tool, agent, repo, or dataset |
| `commercial` | Base **3.2** + prestige | A company or product. No GitHub stars required |
| `event` | Same as commercial (base **3.2**) | A competition, conference, or community site |
| `paper` | Base **3.0** + prestige | A paper, blog post, or long-form write-up |

`event` uses the commercial base on purpose. Competitions are not GitHub repos, and scoring them like one would collapse them to about 1.0.

## Rating rubric

Every entry gets a **1.0–5.0** score, stored in `data/projects.json` and recomputed by the script. It is not a star ranking.

| Signal | How it scores |
|--------|---------------|
| **Stars** (open-source) | `log10(min(stars, 50000))` scaled to **0–2.0**. The cap limits star inflation. Counts above 100,000 score **0**, display as n/a, and cannot lead the top picks on stars. |
| **Maintenance** | Last push ≤30d → 1.5; ≤90d → 1.2; ≤180d → 0.8; ≤365d → 0.4; older → 0.1. **Archived → 0**, and the overall score is capped at 2.5. |
| **Prestige boost** | A manual +0.4–1.5 for AIxCC placements, USENIX/ICML/NDSS papers, Project Zero, XBOW, Cybench/CVE-Bench, and similar. The table is `BOOSTS` in `scripts/update_stats.py`. The longest matching URL key wins. |
| **Open-source base** | +0.5, then stars + maintenance + prestige. |
| **Commercial / event** | Base **3.2** + prestige. |
| **Paper / writing** | Base **3.0** + prestige. |

Last-push dates are not printed on each line. They are stored on the entry and already folded into the rating.

The top picks are the highest-rated **open-source** projects in autonomous pentest, code auditing, LLM fuzzing / cyber reasoning, and CTF solvers. Archived, unmaintained, and anomalous-star entries are left out. Lists, blogs, and commercial products are not on that board; they are rated in their own categories.

## Refreshing the list

```bash
python3 scripts/update_stats.py          # needs network; set GITHUB_TOKEN for higher rate limits
python3 scripts/update_stats.py --offline  # regenerate README and this page from data/projects.json
```

GitHub Actions runs the script on a schedule and pushes the result to `main`.
