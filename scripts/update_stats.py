#!/usr/bin/env python3
"""Refresh GitHub stars / last_commit / archived for awesome-hackbots.

Rewrites ratings in data/projects.json, then regenerates README.md and
docs/methodology.md. The README layout lives in this file; do not hand-edit
README.md — a scheduled workflow overwrites it.

Usage:
  python3 scripts/update_stats.py              # fetch + rate + write README
  python3 scripts/update_stats.py --offline     # rate + README only (no API)
  python3 scripts/update_stats.py --fetch-only  # update projects.json stats only

Requires network for --fetch (default). Uses unauthenticated GitHub REST API
(60 req/hr) or GITHUB_TOKEN / GH_TOKEN for higher limits.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
import time
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "projects.json"
README = ROOT / "README.md"
METHODOLOGY = ROOT / "docs" / "methodology.md"
GH_PAT = re.compile(r"^https?://github\.com/([^/]+)/([^/#?]+)", re.I)

# Prestige boosts keyed by lowercase URL substring
BOOSTS = {
    "usestrix/strix": 1.0,
    "greydgl/pentestgpt": 1.2,
    "vxcontrol/pentagi": 0.8,
    "keygraphhq/shannon": 0.8,
    "aliasrobotics/cai": 0.4,
    "trailofbits/buttercup": 1.2,
    "team-atlanta/aixcc-afc-atlantis": 1.5,
    "theori-io/aixcc-afc-archive": 1.0,
    "fuzzingbrain/afc-crs-all-you-need-is-a-fuzzing-brain": 0.8,
    "shellphish/artiphishell": 0.7,
    "andyzorigin/cybench": 1.0,
    "uiuc-kang-lab/cve-bench": 1.0,
    "bountybench/bountybench": 0.8,
    "google/oss-fuzz-gen": 1.0,
    "google/mantis": 1.0,
    "protectai/vulnhuntr": 0.8,
    "ipa-lab/hackingbuddygpt": 0.8,
    "swe-agent/swe-agent": 1.0,
    "chataflndss/chatafl": 0.8,
    "projectzero.google": 1.5,
    "xbow.com": 1.5,
    "josephthacker.com": 1.0,
    "aicyberchallenge.com": 1.5,
    "arxiv.org/abs/2308.06782": 1.2,  # PentestGPT (USENIX'24); was 2308.02167 (wrong paper)
    "arxiv.org/abs/2402.06664": 1.0,
    "arxiv.org/abs/2409.16165": 1.0,
    "arxiv.org/abs/2408.08926": 1.0,
    "arxiv.org/abs/2503.17332": 1.0,
    "arxiv.org/abs/2505.15216": 0.8,  # BountyBench paper; was 2505.14534 (wrong paper)
    "arxiv.org/abs/2602.07666": 1.0,
    "danielgallen/mcp-server": 0.8,
    "0x4m4/hexstrike-ai": 0.8,
    "mrexodia/ida-pro-mcp": 0.6,
    "lauriewired/ghidramcp": 0.6,
    "horizon3.ai": 0.8,
    "pentera.io": 0.6,
    "darpa.mil/news/2025/aixcc-results": 1.0,
    # 2026-10-27 verified additions (modest; same 0.4–1.5 rubric)
    "nyu-llm-ctf/nyuctf_agents": 0.8,
    "palisaderesearch/intercode": 0.6,
    "palisaderesearch/ai-vs-humans-ctf-report": 1.0,
    "ctf.secure-agent.com": 0.5,
    "neurogrid-ctf": 0.5,
    "kaist-hacking/ctfusion": 0.5,
    # 2026-10-28 verified additions (modest; same 0.4–1.5 rubric).
    # nyuctf_agents_craken is longer than nyuctf_agents so the specific key wins.
    "nyu-llm-ctf/nyuctf_agents_craken": 0.6,
    "aivillage.org/blog/halctf": 0.5,
    "cloud.tencent.com/developer/article/2661083": 0.5,
    "sean.heelan.io": 0.8,
    "seanheelan/anamnesis-release": 0.6,
    # 2026-11-02 verified additions (modest; same 0.4–1.5 rubric).
    "anthropic.com/research/discovering-vulnerabilities-with-claude": 1.0,
    "wiz.io/blog/php2shell": 0.8,
    "hexrayssa/ida-mcp": 0.6,
    "facebookincubator/zurp": 0.4,
    "ctfy.tsinghua.edu.cn": 0.5,
    "dreadnode.io/research/scopebench": 0.5,
    # 2026-11-03 verified additions (modest; same 0.4–1.5 rubric).
    "garagehq/nightcrawler": 0.4,
    "tenzai.com": 0.6,
    "githubsecuritylab/seclab-taskflow-agent": 0.6,
    "tsecbench.zc.tencent.com": 0.5,
    "shadu.baidu.com/article/2010": 0.5,
    "geekcon.top": 0.5,
    "arcanum-sec.com": 0.6,
    "cloud.google.com/blog/topics/threat-intelligence/artex-and-friends": 0.8,
    # 2026-11-10 verified additions (modest; same rubric).
    # Incalmo is +0.3 so the verified 3.2 holds (formula alone rounds to 2.9).
    "gadievron/raptor": 0.4,
    "cylabcyberautonomy/incalmo": 0.3,
    "openai.com/index/introducing-gpt-6-cyber": 0.8,
    # 6th at the AIxCC Final. Key includes -crs so the archived ASC repo is not boosted.
    "42-b3yond-6ug/42-b3yond-6ug-crs": 0.5,
    # 2026-11-11 verified additions (modest; same 0.4–1.5 rubric).
    "ctf.huntress.com/events": 0.5,
    "research.checkpoint.com/2026/hacking-on-autopilot": 0.5,
    "arxiv.org/abs/2611.10723": 0.5,
    # 2026-11-15 verified additions (modest; same 0.4–1.5 rubric).
    "s1n6h/pentest-harness": 0.4,
    "arxiv.org/abs/2611.16565": 0.5,
    "arxiv.org/abs/2611.06257": 0.5,
    "arxiv.org/abs/2609.34450": 0.5,
    "aisi.gov.uk/blog/our-evaluation-of-claude-mythos-previews-cyber-capabilities": 1.0,
    # 2026-11-16 verified additions (modest; same 0.4–1.5 rubric).
    # HTTP Terminator repo is +0.5 so the verified 2.7 holds (formula alone ~2.2).
    # Key includes the github owner/repo slash so it does not also match the write-up.
    "portswigger/http-terminator": 0.5,
    # BH USA/DEF CON 2026 write-up; paper base 3.0 + 1.0 = 4.0.
    # Canonical slug changed 2026-11-18; /research/http-terminator redirects here.
    "portswigger.net/research/can-ai-do-novel-security-research": 1.0,
    # James Kettle profile; paper base 3.0 + 0.8 = 3.8 (same band as Sean Heelan).
    "portswigger.net/research/james-kettle": 0.8,
    # Snyk VulnBench 2.0 is +0.3 so the verified 3.3 holds (paper base is 3.0).
    "arxiv.org/abs/2610.38617": 0.3,
    # FBI FLASH on ARTEX; paper base 3.0 + 0.5 = 3.5 (same band as the Check Point advisory).
    "ic3.gov/csa/2026/261113": 0.5,
    # 2026-11-17 verified additions (modest; same 0.4-1.5 rubric).
    # Unit 42 Cairn report; paper base 3.0 + 0.5 = 3.5, same band as Check Point/FBI ARTEX.
    "unit42.paloaltonetworks.com/cairn-framework": 0.5,
    # GTIG AI Threat Tracker; 3.8, same as the GTIG ARTEX post.
    "agentic-threat-activity-crosses-a-significant-threshold": 0.8,
    # 2026-11-18 verified additions (modest; same 0.4-1.5 rubric).
    # Trident (Layer8) HackerOne VDP #1; commercial base 3.2 + 0.4 = 3.6.
    "layer8.jp/en/blog/hackerone-vdp-2026-q3-first-place": 0.4,
    # Dawn Song / Berkeley RDI; paper base 3.0 + 0.8 = 3.8 (same band as Sean Heelan / James Kettle).
    "dawnsong.io": 0.8,
    # Daniel Kang / UIUC Kang Lab; paper base 3.0 + 0.6 = 3.6.
    "ddkang.github.io": 0.6,
    # gori is +0.1 so the verified 3.0 holds (formula alone rounds to 2.9).
    "hahwul/gori": 0.1,
    # 2026-11-19 verified additions (modest; same 0.4-1.5 rubric).
    # RuoJi6/ARTEX: Baidu Agent+ challenge winner and widely reported (FBI FLASH, GTIG).
    # Owner/repo key so write-ups that already mention ARTEX in the path are not boosted again.
    # sapper-v2 is intentionally absent: its contest results are self-reported.
    "ruoji6/artex": 0.5,
    # 2026-11-23 verified additions (modest; same 0.4-1.5 rubric).
    "mononices/antihydra": 0.4,   # CSAW'26 MENA LLM CTF Attack Competition 2nd place
    # AWS MadPot ARTEX report; paper base 3.0 + 0.5 = 3.5 (same band as FBI FLASH / Unit 42).
    "aws.amazon.com/blogs/security/amazon-threat-intelligence-observes-threat-actors-running-cybercrime-campaigns-with-artex": 0.5,
    # Microsoft Storm-3358 ARTEX report; paper base 3.0 + 0.4 = 3.4.
    "microsoft.com/en-us/security/blog/2026/11/06/artex-abuse-expands": 0.4,
    # 2026-11-26 verified additions (modest; same 0.4-1.5 rubric).
    "microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex": 0.5,
    "acn.gov.it/portale/w/impiego-di-agenti-di-ia": 0.5,
    "bacs.admin.ch/en/26-ki-agenten": 0.3,
    "elastic.co/security-labs/threat-command/agentic-offensive-frameworks": 0.5,
    # 2026-12-03 verified additions (modest; same 0.4-1.5 rubric).
    # Sec-ACE is +0.6 so the verified 2.9 holds (formula alone ~2.3: new repo, 3 stars); Cisco Foundation AI, 1,294 envs, 28-model leaderboard.
    "cisco-foundation-ai/sec-ace": 0.6,
    # CyberDualEval, NeurIPS 2026 E&D; paper base 3.0 + 0.3 = 3.3.
    "arxiv.org/abs/2611.30533": 0.3,
    # Microsoft CyberStrikeAI Linux report; paper base 3.0 + 0.5 = 3.5 (same band as the 25 Nov Microsoft ARTEX guide).
    "microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework": 0.5,
    # Only if optional entry C2 (SCAN-MCP, ICSE 2027) is added; paper base 3.0 + 0.3 = 3.3.
    "arxiv.org/abs/2611.36552": 0.3,
    # 2026-12-04 verified additions (modest; same 0.4-1.5 rubric).
    # Hyenas: 266 CVEs (73.7% critical or high) including the Linux kernel, 91% on CyberGym (#1 as of Aug 2026).
    # Paper base 3.0 + 0.8 = 3.8 (same band as Sean Heelan / Dawn Song).
    "arxiv.org/abs/2612.04546": 0.8,
    # Perplexity Cairn campaign write-up; +0.2 so the verified 3.2 holds (paper base is 3.0).
    "perplexity.ai/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker": 0.2,
    # AWS MadPot 12-month AI-agent findings (Amy Herzog, re:Invent); +0.2 so the verified 3.2 holds (paper base is 3.0).
    "aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence": 0.2,
    # 2026-12-07 verified additions (modest; same 0.4-1.5 rubric).
    # Sophos CTU ARTEX financial campaign; paper base 3.0 + 0.5 = 3.5 (same band as FBI FLASH / Unit 42 / AWS MadPot).
    "sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign": 0.5,
    # 2026-12-09 verified additions (modest; same 0.4-1.5 rubric).
    # DeepAudit is +0.1 so the verified 3.7 holds (formula alone rounds to 3.6).
    "lintsinghua/deepaudit": 0.1,
    # FBI PSA I-120526-PSA; paper base 3.0 + 0.5 = 3.5 (same band as the FBI FLASH).
    # The FLASH key is the CSA path, so this PSA URL needs its own key.
    "ic3.gov/psa/2026/psa261205": 0.5,
    # 2026-12-18 verified additions (modest; same 0.4-1.5 rubric).
    # Google Gemini Titanium; commercial base 3.2 + 0.8 = 4.0 (same band as GPT-6 Cyber).
    "blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense": 0.8,
}

# Above this, a star total is not credible adoption for this list (REA: ~393k
# on a repo created 2026-04-14). Those counts score 0, display as n/a, and
# cannot place an entry on the leaderboard. The 50k cap still applies below it.
ANOMALOUS_STARS = 100_000

CATEGORY_ORDER = [
    "Autonomous Pentest Agents",
    "Commercial Hackbots",
    "Frameworks, Skills & Harnesses",
    "Code Auditing & SAST Agents",
    "LLM Fuzzing & Cyber Reasoning Systems",
    "Security MCP Servers",
    "Reverse Engineering Agents",
    "CTF Solvers & Agents",
    "Bug Bounty & Recon",
    "Benchmarks & Datasets",
    "Research Papers",
    "Talks, Blogs & Writing",
    "Competitions",
    "People & Communities",
    "Related Awesome Lists",
]

LEADERBOARD_CATEGORIES = {
    "Autonomous Pentest Agents",
    "LLM Fuzzing & Cyber Reasoning Systems",
    "Code Auditing & SAST Agents",
    "CTF Solvers & Agents",
}

TYPE_LABEL = {
    "open-source": "open source",
    "commercial": "commercial",
    "event": "event",
    "paper": "paper",
}

# Notes at or under this length stay on the entry line. Longer notes keep a
# short lead on the line and the rest in a footnote or a collapsed block.
INLINE_MAX = 220
# A finished sentence can stay on the entry line even when the rest of the note
# is folded. Longer sentences are previewed at ELLIPSIS_AT and the full note
# is kept in the collapsed block.
LEAD_MAX = 220
ELLIPSIS_AT = 140
LEAD_MIN = 48
FOOTNOTE_MAX = 260
TOP_PICK_LEAD = 110
TOP_PICKS = 15

_ABBREV = {"e", "g", "i", "vs", "dr", "mr", "st", "jr", "sr", "etc", "al", "fig", "eq"}
_INACTIVE_NOTE = re.compile(
    r"\[ARCHIVED\]|\bunmaintained\b|\bhistorical\b|\bno longer maintained\b",
    re.I,
)
_REPORT_NOTE = re.compile(
    r"\b(reported|real attack|real attacks|abused|advisory|advisories)\b",
    re.I,
)


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


def gh_headers() -> dict:
    h = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "awesome-hackbots-update-stats",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        h["Authorization"] = f"Bearer {token}"
    return h


def fetch_repo(owner: str, repo: str) -> dict:
    url = f"https://api.github.com/repos/{owner}/{repo}"
    req = urllib.request.Request(url, headers=gh_headers())
    with urllib.request.urlopen(req, timeout=30) as r:
        item = json.load(r)
    return {
        "stars": item["stargazers_count"],
        "last_commit": item["pushed_at"],
        "archived": bool(item["archived"]),
        "html_url": item["html_url"],
        "found": True,
    }


def stars_anomalous(stars: int | None) -> bool:
    return bool(stars and int(stars) > ANOMALOUS_STARS)


def star_component(stars: int | None) -> float:
    if not stars or stars <= 0 or stars_anomalous(stars):
        return 0.0
    # Cap dampens ordinary star-farming below the anomalous cutoff
    s = min(int(stars), 50_000)
    # log10(1)=0 … log10(50001)≈4.7 → map to 0…2.0
    return min(2.0, math.log10(s + 1) / math.log10(50_001) * 2.0)


def maint_component(last_commit: str | None, archived: bool, now: datetime) -> float:
    if archived:
        return 0.0
    if not last_commit:
        return 0.4
    raw = last_commit.strip().replace("Z", "+00:00")
    # Non-GitHub entries (and a rate-limit fallback) may store a bare YYYY-MM-DD.
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", raw):
        raw += "T00:00:00+00:00"
    dt = datetime.fromisoformat(raw)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    days = (now - dt).days
    if days <= 30:
        return 1.5
    if days <= 90:
        return 1.2
    if days <= 180:
        return 0.8
    if days <= 365:
        return 0.4
    return 0.1


def boost_for(url: str) -> float:
    """Longest matching key wins so a repo name that extends another keeps its own boost.

    Example: nyuctf_agents (0.8) is a substring of nyuctf_agents_craken (0.6).
    Equal-length ties still take the higher value.
    """
    u = url.lower()
    best_len = -1
    best = 0.0
    for k, v in BOOSTS.items():
        if k not in u:
            continue
        if len(k) > best_len or (len(k) == best_len and v > best):
            best_len = len(k)
            best = v
    return best


def compute_rating(p: dict, now: datetime) -> float:
    typ = p.get("type", "open-source")
    # event shares the commercial base. Without this, competitions would
    # fall through to the open-source formula and collapse to ~1.0.
    if typ in ("commercial", "event"):
        return round(min(5.0, max(1.0, 3.2 + boost_for(p["url"]))), 1)
    if typ == "paper":
        return round(min(5.0, max(1.0, 3.0 + boost_for(p["url"]))), 1)
    # open-source
    sc = star_component(p.get("stars"))
    mc = maint_component(p.get("last_commit"), p.get("archived", False), now)
    bc = boost_for(p["url"])
    total = 0.5 + sc + mc + bc
    if p.get("archived"):
        total = min(total, 2.5)
    return round(min(5.0, max(1.0, total)), 1)


def fmt_stars(n: int | None) -> str:
    if n is None:
        return "—"
    if stars_anomalous(n):
        return "n/a"
    if n >= 1000:
        return f"{n/1000:.1f}k".replace(".0k", "k")
    return str(n)


def md_text(s: str) -> str:
    """Keep literal '<' from being parsed as an HTML tag (for example '<3h')."""
    return s.replace("<", "&lt;")


def md_link_text(name: str) -> str:
    return md_text(name).replace("[", "\\[").replace("]", "\\]")


def heading_anchor(text: str) -> str:
    # Same slug GitHub uses: drop punctuation, collapse whitespace to one hyphen.
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def is_inactive(p: dict) -> bool:
    if p.get("archived"):
        return True
    return bool(_INACTIVE_NOTE.search(p.get("note") or ""))


def fmt_meta(p: dict) -> str:
    rating = f"★ {p['rating']:.1f}"
    stars = p.get("stars")
    if stars is None:
        return rating
    shown = fmt_stars(stars)
    if shown == "n/a":
        return f"{rating} · n/a"
    return f"{rating} · {shown}⭐"


def _is_abbrev(note: str, dot: int) -> bool:
    k = dot - 1
    while k >= 0 and note[k].isalpha():
        k -= 1
    word = note[k + 1 : dot]
    return len(word) <= 1 or word.lower() in _ABBREV


def _cut_points(note: str) -> list[int]:
    """Indexes where a sentence can end: after . ! or ?, before the whitespace."""
    points: list[int] = []
    depth = 0
    for i, c in enumerate(note):
        if c == "(":
            depth += 1
            continue
        if c == ")" and depth:
            depth -= 1
            continue
        if depth != 0 or c not in ".!?" or i + 1 >= len(note):
            continue
        if c == "." and _is_abbrev(note, i):
            continue
        j = i + 1
        while j < len(note) and note[j] in "\"')]":
            j += 1
        if j >= len(note) or not note[j].isspace():
            continue
        k = j
        while k < len(note) and note[k].isspace():
            k += 1
        if k >= len(note):
            continue
        nxt = note[k]
        if nxt.isupper() or nxt.isdigit() or note.startswith(("http://", "https://", "www."), k):
            points.append(j)
    reported = re.search(r"\s(?=Reported\b)", note)
    if reported:
        points.append(reported.start())
    return sorted(set(points))


def presentation(note: str, lead_max: int = LEAD_MAX) -> tuple[str, str | None, str]:
    """Split a note into a scan line and optional extra text.

    Returns (lead, extra, mode). mode is 'inline', 'tail', or 'full'.
    'tail' means lead + whitespace + extra reconstructs the note.
    'full' means the scan line is a shortened prefix and extra is the whole note.
    """
    note = note.strip()
    if not note or len(note) <= INLINE_MAX:
        return note, None, "inline"
    for cut in _cut_points(note):
        if LEAD_MIN <= cut <= lead_max:
            lead = note[:cut].rstrip()
            extra = note[cut:].strip()
            if lead and extra:
                return lead, extra, "tail"
    chunk = note[:ELLIPSIS_AT]
    sp = chunk.rfind(" ")
    if sp >= LEAD_MIN:
        chunk = chunk[:sp]
    lead = chunk.rstrip(" ,;:.") + "…"
    return lead, note, "full"


def clip_lead(lead: str, limit: int) -> str:
    """Shorten a lead for the top-picks board. The category line keeps the full lead."""
    if len(lead) <= limit:
        return lead
    sp = lead.rfind(" ", 0, limit)
    clipped = lead[:sp] if sp >= 40 else lead[:limit]
    return clipped.rstrip(" ,;:.") + "…"


def _fold_label(extra: str, mode: str) -> str:
    if mode == "full":
        return "Full note"
    if _REPORT_NOTE.search(extra):
        return "Real-world reports"
    return "More detail"


def render_fold(extra: str, mode: str) -> list[str]:
    body = md_text(extra)
    # Short tails stay visible as a footnote. Walls of text collapse.
    if mode == "tail" and len(extra) <= FOOTNOTE_MAX:
        return [f"  <sub>{body}</sub>"]
    label = _fold_label(extra, mode)
    return [
        "  <details>",
        f"  <summary>{label}</summary>",
        "",
        f"  {body}",
        "",
        "  </details>",
    ]


def render_entry(
    p: dict,
    *,
    bullet: str,
    majority: str | None = None,
    with_category: bool = False,
    fold: bool = True,
) -> list[str]:
    note = (p.get("note") or "").strip()
    lead, extra, mode = presentation(note)
    shown = clip_lead(lead, TOP_PICK_LEAD) if with_category else lead
    line = f"{bullet} **[{md_link_text(p['name'])}]({p['url']})** - {md_text(shown)}"
    if majority and p.get("type") != majority:
        line += f" · {TYPE_LABEL.get(p.get('type'), p.get('type'))}"
    line += f" {fmt_meta(p)}"
    if with_category:
        line += f" · {p['category']}"
    lines = [line]
    if fold and extra:
        lines.extend(render_fold(extra, mode))
    return lines


def majority_type(items: list[dict]) -> str:
    return Counter(p.get("type") for p in items).most_common(1)[0][0]


def render_methodology() -> str:
    return """# How Awesome Hackbots is scored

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
"""


CATEGORY_BLURBS = {
    "Autonomous Pentest Agents": "End-to-end or multi-agent systems that plan and execute offensive assessments with LLMs.",
    "Commercial Hackbots": "Vendors shipping autonomous or AI-assisted offensive testing / AppSec products.",
    "Frameworks, Skills & Harnesses": "Agent skills, harnesses, and scaffolding that turn coding agents into security operators.",
    "Code Auditing & SAST Agents": "LLM agents and neurosymbolic tools that hunt vulnerabilities in source code.",
    "LLM Fuzzing & Cyber Reasoning Systems": "LLM-guided fuzzers and DARPA AIxCC-style cyber reasoning systems (find + prove + patch).",
    "Security MCP Servers": "Model Context Protocol servers that expose offensive security tools to AI clients.",
    "Reverse Engineering Agents": "LLM assistants and MCP bridges for IDA, Ghidra, Binary Ninja, JADX, and friends.",
    "CTF Solvers & Agents": "Agents that autonomously solve CTF challenges and interactive exploit tasks.",
    "Bug Bounty & Recon": "AI-assisted recon, scanning, reporting, and bounty workflows.",
    "Benchmarks & Datasets": "Evaluation suites for measuring hackbot / cyber-agent capability.",
    "Research Papers": "Foundational and recent papers on autonomous hacking, CTF agents, and CRS.",
    "Talks, Blogs & Writing": "Essays, vendor write-ups, and research blogs that define the space.",
    "Competitions": "AI-for-offense competitions and challenge series.",
    "People & Communities": "Researchers, labs, and orgs shaping the hackbot ecosystem.",
    "Related Awesome Lists": "Sibling curated lists and closely related resources (we write our own descriptions).",
}


def render_readme(doc: dict) -> str:
    projects = doc["projects"]
    meta = doc.get("meta", {})
    by_cat: dict[str, list] = defaultdict(list)
    for p in projects:
        by_cat[p["category"]].append(p)

    gen = meta.get("generated_at", now_utc().isoformat())
    gen_day = gen[:10]
    n = len(projects)

    lines: list[str] = [
        "# Awesome Hackbots [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
        "",
        "> A curated list of hackbots: AI agents and LLM-powered tools for offensive security, "
        "plus the benchmarks, papers, and competitions around them.",
        "",
        "Curated by [Rafael Gacek](https://bersec.me)",
        "",
        f"[![entries](https://img.shields.io/badge/entries-{n}-blue?style=flat-square)](#contents) "
        "[![license](https://img.shields.io/badge/license-CC0-lightgrey?style=flat-square)](LICENSE)",
        "",
        "## Contents",
        "",
        "- [Top picks](#top-picks)",
        "- [How ratings work](docs/methodology.md)",
    ]
    for cat in CATEGORY_ORDER:
        items = by_cat.get(cat)
        if items:
            lines.append(f"- [{cat}](#{heading_anchor(cat)}) ({len(items)})")
    lines += [
        "- [Contributing](#contributing)",
        "- [Disclaimer](#disclaimer)",
        "",
        "## Top picks",
        "",
        "Highest-rated open-source pentest agents, code auditors, fuzzers, and CTF solvers "
        "that are still maintained. The score follows the [rating rubric](docs/methodology.md), "
        "not star count alone.",
        "",
    ]
    picks = [
        p
        for p in projects
        if p["type"] == "open-source"
        and p["category"] in LEADERBOARD_CATEGORIES
        and not is_inactive(p)
        and not stars_anomalous(p.get("stars"))
    ][:TOP_PICKS]
    for i, p in enumerate(picks, 1):
        lines.extend(
            render_entry(p, bullet=f"{i}.", with_category=True, fold=False)
        )
    lines.append("")

    for cat in CATEGORY_ORDER:
        items = by_cat.get(cat)
        if not items:
            continue
        items = sorted(items, key=_sort_key)
        active = [p for p in items if not is_inactive(p)]
        inactive = [p for p in items if is_inactive(p)]
        majority = majority_type(items)
        lines += [f"## {cat}", ""]
        blurb = CATEGORY_BLURBS.get(cat)
        if blurb:
            lines += [blurb, ""]
        if active:
            for p in active:
                lines.extend(render_entry(p, bullet="-", majority=majority))
            lines.append("")
        if inactive and active:
            lines += [
                "<details>",
                f"<summary>Archived and unmaintained ({len(inactive)})</summary>",
                "",
            ]
            for p in inactive:
                lines.extend(render_entry(p, bullet="-", majority=majority))
            lines += ["", "</details>", ""]
        elif inactive:
            lines.append("Every entry in this category is archived or unmaintained.")
            lines.append("")
            for p in inactive:
                lines.extend(render_entry(p, bullet="-", majority=majority))
            lines.append("")

    lines += [
        "## Contributing",
        "",
        "See [CONTRIBUTING.md](CONTRIBUTING.md). PRs welcome for new verified agents, benchmarks, "
        "and MCP servers. Add the entry to `data/projects.json` and regenerate the README; "
        "a hand-edit of this file is overwritten on the next run. Please do not submit unverified, "
        "low-effort, or purely defensive-only tools (those belong in LLM-security lists).",
        "",
        "```bash",
        "python3 scripts/update_stats.py          # needs network; set GITHUB_TOKEN for higher rate limits",
        "python3 scripts/update_stats.py --offline  # regenerate README from existing data/projects.json",
        "```",
        "",
        "## Disclaimer",
        "",
        "This list is for **authorized** security testing, research, and education only. "
        "Many tools can cause damage if misused. Always obtain explicit permission before testing systems you do not own. "
        "Maintainers are not responsible for misuse. Inclusion does not endorse legality, safety, or quality.",
        "",
        "## License",
        "",
        "[CC0 1.0 Universal](LICENSE) — public domain dedication.",
        "",
        "---",
        "",
        f"<sub>Maintained by [Rafael Gacek](https://bersec.me) ([BerSec](https://github.com/BerSecHub)) · "
        f"Polish pentester (OSCP / BSCP / AIRTP+) · Stats generated {gen_day} UTC · {n} entries</sub>",
        "",
    ]
    return "\n".join(lines)


def assert_readme_complete(doc: dict, text: str) -> None:
    """Fail the run if the generated README drops an entry, URL, rating, or note."""
    projects = doc["projects"]
    problems: list[str] = []
    bullets = re.findall(r"(?m)^- \*\*\[", text)
    if len(bullets) != len(projects):
        problems.append(f"entry lines {len(bullets)} != {len(projects)}")
    urls = [p["url"] for p in projects]
    if len(urls) != len(set(urls)):
        problems.append("duplicate URLs in projects.json")
    if doc.get("meta", {}).get("entry_count") != len(projects):
        problems.append("meta.entry_count does not match the project list")
    opens = text.count("<details>")
    closes = text.count("</details>")
    if opens != closes:
        problems.append(f"unbalanced details tags ({opens} open, {closes} close)")
    for p in projects:
        if text.count(p["url"]) < 1:
            problems.append(f"missing url: {p['name']}")
            continue
        note = (p.get("note") or "").strip()
        lead, extra, mode = presentation(note)
        if md_text(lead) not in text:
            problems.append(f"missing lead: {p['name']}")
        if mode == "inline":
            if note and md_text(note) not in text:
                problems.append(f"missing note: {p['name']}")
        elif mode == "tail":
            if md_text(extra or "") not in text:
                problems.append(f"missing note tail: {p['name']}")
        elif md_text(note) not in text:
            problems.append(f"missing full note: {p['name']}")
        rating = f"★ {p['rating']:.1f}"
        if not any(p["url"] in line and rating in line for line in text.splitlines()):
            problems.append(f"rating not on entry line: {p['name']}")
        if p.get("stars") is not None:
            shown = fmt_stars(p.get("stars"))
            if not any(p["url"] in line and shown in line for line in text.splitlines()):
                problems.append(f"stars not on entry line: {p['name']}")
    if problems:
        detail = "\n".join(f"  - {item}" for item in problems[:40])
        raise SystemExit(f"README completeness check failed:\n{detail}")


def load() -> dict:
    return json.loads(DATA.read_text())


def save(doc: dict) -> None:
    DATA.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(doc, indent=2) + "\n")


def refresh_github(doc: dict, sleep_s: float = 0.85) -> tuple[int, int]:
    now = now_utc()
    ok = fail = 0
    projects = doc["projects"]
    for i, p in enumerate(projects):
        m = GH_PAT.match(p["url"])
        if not m:
            continue
        owner, repo = m.group(1), m.group(2)
        try:
            info = fetch_repo(owner, repo)
            p["stars"] = info["stars"]
            p["last_commit"] = info["last_commit"]
            p["archived"] = info["archived"]
            # keep canonical html url if redirected
            if info.get("html_url"):
                p["url"] = info["html_url"]
            ok += 1
            print(f"[{ok+fail}] {owner}/{repo}: ★{info['stars']} archived={info['archived']}")
        except urllib.error.HTTPError as e:
            fail += 1
            print(f"[{ok+fail}] {owner}/{repo}: HTTP {e.code}", file=sys.stderr)
            if e.code in (403, 429):
                print("Rate limited; sleeping 70s…", file=sys.stderr)
                time.sleep(70)
        except Exception as e:
            fail += 1
            print(f"[{ok+fail}] {owner}/{repo}: {e}", file=sys.stderr)
        time.sleep(sleep_s)
    doc.setdefault("meta", {})["generated_at"] = now.isoformat()
    doc["meta"]["last_fetch_ok"] = ok
    doc["meta"]["last_fetch_fail"] = fail
    return ok, fail


_OLD_ANOMALY_FLAGS = (
    "[star count looks anomalously high — rating uses capped stars]",
    "[star count looks anomalously high - rating uses capped stars]",
)


def _sort_key(p: dict) -> tuple:
    # Anomalous totals must not win ties the way a real star count would.
    stars = 0 if stars_anomalous(p.get("stars")) else (p.get("stars") or 0)
    return (-p["rating"], -stars, p["name"].lower())


def apply_ratings(doc: dict) -> None:
    now = now_utc()
    for p in doc["projects"]:
        p["rating"] = compute_rating(p, now)
        note = p.get("note") or ""
        for flag in _OLD_ANOMALY_FLAGS:
            note = note.replace(flag, "")
        note = re.sub(r"\s{2,}", " ", note).strip()
        if p.get("archived") and "[ARCHIVED]" not in note:
            note = f"{note} [ARCHIVED]".strip()
        # Accept "excluded from the rating" as well, so a note that already
        # explains the exclusion is not given a second boilerplate sentence.
        lowered = note.lower()
        already_excluded = (
            "excluded from rating" in lowered or "excluded from the rating" in lowered
        )
        if stars_anomalous(p.get("stars")) and not already_excluded:
            note = f"{note} Star count excluded from rating (looks anomalously high).".strip()
        p["note"] = note
    doc["projects"].sort(key=_sort_key)
    doc.setdefault("meta", {})["entry_count"] = len(doc["projects"])
    doc["meta"]["generated_at"] = now.isoformat()
    doc["meta"]["rating_rubric"] = {
        "scale": "1.0–5.0",
        "open_source": (
            "0.5 base + star_component(≤2.0 using log10 of min(stars,50000); "
            "stars above 100000 score 0 and display as n/a) "
            "+ maintenance(≤1.5) + prestige boost(≤1.5); archived capped at 2.5"
        ),
        "maintenance": "≤30d=1.5, ≤90d=1.2, ≤180d=0.8, ≤365d=0.4, older=0.1; archived=0",
        "commercial": "base 3.2 + prestige boost",
        "event": "base 3.2 + prestige boost (competitions and community events; same formula as commercial)",
        "paper": "base 3.0 + prestige boost",
        "prestige_examples": "AIxCC placements, USENIX/ICML/NDSS, Project Zero, XBOW, major benchmarks",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--offline", action="store_true", help="Skip GitHub API; just re-rate and render README")
    ap.add_argument("--fetch-only", action="store_true", help="Fetch stats only; do not write README")
    ap.add_argument("--sleep", type=float, default=0.85, help="Delay between GitHub API calls")
    args = ap.parse_args()

    if not DATA.exists():
        print(f"Missing {DATA}", file=sys.stderr)
        return 1
    doc = load()

    if not args.offline:
        print("Fetching GitHub repository stats…")
        refresh_github(doc, sleep_s=args.sleep)
        apply_ratings(doc)
        save(doc)
        print(f"Wrote {DATA}")
    else:
        apply_ratings(doc)
        save(doc)
        print(f"Re-rated offline → {DATA}")

    if not args.fetch_only:
        text = render_readme(doc)
        assert_readme_complete(doc, text)
        README.write_text(text)
        METHODOLOGY.parent.mkdir(parents=True, exist_ok=True)
        METHODOLOGY.write_text(render_methodology())
        print(f"Wrote {README}")
        print(f"Wrote {METHODOLOGY}")
        c = Counter(p["category"] for p in doc["projects"])
        for cat in CATEGORY_ORDER:
            if cat in c:
                print(f"  {c[cat]:3d}  {cat}")
        print(f"Total: {len(doc['projects'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
