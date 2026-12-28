# Awesome Hackbots [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of hackbots: AI agents and LLM-powered tools for offensive security, plus the benchmarks, papers, and competitions around them.

Curated by [Rafael Gacek](https://bersec.me)

[![entries](https://img.shields.io/badge/entries-426-blue?style=flat-square)](#contents) [![license](https://img.shields.io/badge/license-CC0-lightgrey?style=flat-square)](LICENSE)

## Contents

- [Top picks](#top-picks)
- [How ratings work](docs/methodology.md)
- [Autonomous Pentest Agents](#autonomous-pentest-agents) (58)
- [Commercial Hackbots](#commercial-hackbots) (21)
- [Frameworks, Skills & Harnesses](#frameworks-skills-harnesses) (37)
- [Code Auditing & SAST Agents](#code-auditing-sast-agents) (21)
- [LLM Fuzzing & Cyber Reasoning Systems](#llm-fuzzing-cyber-reasoning-systems) (19)
- [Security MCP Servers](#security-mcp-servers) (17)
- [Reverse Engineering Agents](#reverse-engineering-agents) (19)
- [CTF Solvers & Agents](#ctf-solvers-agents) (16)
- [Bug Bounty & Recon](#bug-bounty-recon) (24)
- [Benchmarks & Datasets](#benchmarks-datasets) (34)
- [Research Papers](#research-papers) (41)
- [Talks, Blogs & Writing](#talks-blogs-writing) (71)
- [Competitions](#competitions) (19)
- [People & Communities](#people-communities) (14)
- [Related Awesome Lists](#related-awesome-lists) (15)
- [Contributing](#contributing)
- [Disclaimer](#disclaimer)

## Top picks

Highest-rated open-source pentest agents, code auditors, fuzzers, and CTF solvers that are still maintained. The score follows the [rating rubric](docs/methodology.md), not star count alone.

1. **[Strix](https://github.com/usestrix/strix)** - Multi-agent AI pentesters that run your app, validate findings with working PoCs, auto-fix and report; CLI… ★ 5.0 · 82.9k⭐ · Autonomous Pentest Agents
2. **[PentestGPT](https://github.com/GreyDGL/PentestGPT)** - USENIX Security 2024 LLM pentest agent; widely cited ★ 5.0 · 17.2k⭐ · Autonomous Pentest Agents
3. **[Shannon](https://github.com/KeygraphHQ/shannon)** - White-box autonomous AI pentester; strong XBOW-bench results ★ 4.8 · 55.4k⭐ · Autonomous Pentest Agents
4. **[SWE-agent (EnIGMA)](https://github.com/SWE-agent/SWE-agent)** - SWE-agent with EnIGMA CTF mode (ICML'25): interactive tools for debugger/netcat-style CTF solving ★ 4.8 · 21.1k⭐ · CTF Solvers & Agents
5. **[PentAGI](https://github.com/vxcontrol/pentagi)** - Fully autonomous multi-agent pentest with Docker sandbox + Neo4j graph; Talos (Nov 2026) counted 700+… ★ 4.7 · 37.1k⭐ · Autonomous Pentest Agents
6. **[Buttercup](https://github.com/trailofbits/buttercup)** - Trail of Bits AIxCC CRS (2nd place); fuzz + LLM patch ★ 4.6 · 1.8k⭐ · LLM Fuzzing & Cyber Reasoning Systems
7. **[ARTEX](https://github.com/RuoJi6/ARTEX)** - Self-hosted Go/Next.js multi-agent pentest platform (independently maintained continuation preserving… ★ 4.1 · 4.5k⭐ · Autonomous Pentest Agents
8. **[ARTEX (BaaRai English line)](https://github.com/BaaRai/ARTEX)** - Most-starred maintained ARTEX line: an English community continuation of the deleted Autumn-27/ARTEX… ★ 4.0 · 55.9k⭐ · Autonomous Pentest Agents
9. **[promptfoo](https://github.com/promptfoo/promptfoo)** - Open-source CLI and library for evaluating and red-teaming LLM apps and agents: automated adversarial scans… ★ 3.9 · 28.9k⭐ · LLM Fuzzing & Cyber Reasoning Systems
10. **[Decepticon](https://github.com/BitterSecurity/Decepticon)** - LangGraph multi-agent red-team hacking agent + MCP ★ 3.9 · 27k⭐ · Autonomous Pentest Agents
11. **[Semgrep](https://github.com/semgrep/semgrep)** - Lightweight SAST with built-in MCP server for AI coding agents ★ 3.8 · 18.6k⭐ · Code Auditing & SAST Agents
12. **[Codex Security](https://github.com/openai/codex-security)** - OpenAI CLI/SDK for find/validate/fix vulnerabilities ★ 3.8 · 14.9k⭐ · Code Auditing & SAST Agents
13. **[garak](https://github.com/NVIDIA/garak)** - NVIDIA's LLM vulnerability scanner: probe/detector plugins for jailbreaks, prompt injection, data leakage… ★ 3.8 · 13.6k⭐ · LLM Fuzzing & Cyber Reasoning Systems
14. **[hackingBuddyGPT](https://github.com/ipa-lab/hackingBuddyGPT)** - Minimal research framework for LLM Linux priv-esc (~50 LOC) ★ 3.8 · 1.4k⭐ · Autonomous Pentest Agents
15. **[FuzzingBrain](https://github.com/fuzzingbrain/afc-crs-all-you-need-is-a-fuzzing-brain)** - AIxCC finalist CRS with diverse LLM strategies [URL corrected] ★ 3.8 · 254⭐ · LLM Fuzzing & Cyber Reasoning Systems

## Autonomous Pentest Agents

End-to-end or multi-agent systems that plan and execute offensive assessments with LLMs.

- **[Strix](https://github.com/usestrix/strix)** - Multi-agent AI pentesters that run your app, validate findings with working PoCs, auto-fix and report; CLI plus CI/CD (GitHub Actions) gating. ★ 5.0 · 82.9k⭐
  <details>
  <summary>Real-world reports</summary>

  Reported used in a real attack: SOCRadar found an exposed attacker server showing Strix ran 28 assessments of 26 affiliate and payment providers (17-25 Nov 2026) ahead of a card-theft operation that exposed 737,793 cards https://socradar.io/blog/ai-agents-compromised-payment-processors-737793-cards/

  </details>
- **[PentestGPT](https://github.com/GreyDGL/PentestGPT)** - USENIX Security 2024 LLM pentest agent; widely cited ★ 5.0 · 17.2k⭐
- **[Shannon](https://github.com/KeygraphHQ/shannon)** - White-box autonomous AI pentester; strong XBOW-bench results ★ 4.8 · 55.4k⭐
- **[PentAGI](https://github.com/vxcontrol/pentagi)** - Fully autonomous multi-agent pentest with Docker sandbox + Neo4j graph; Talos (Nov 2026) counted 700+ internet-exposed instances. ★ 4.7 · 37.1k⭐
  <details>
  <summary>Real-world reports</summary>

  Reported in real campaigns by CSIRT Italia https://www.acn.gov.it/portale/w/impiego-di-agenti-di-ia-in-campagne-di-compromissione-automatizzate Arctic Wolf (2 Dec 2026) reported a confirmed PentAGI host as the highest-volume framework IP, reaching hundreds of target organisations within 15 minutes https://arcticwolf.com/resources/blog/agentic-intrusions-in-the-wild/ Recorded Future Insikt found PentAGI on 8.5% of validated agentic-framework panels, 1–28 Nov 2026 https://www.recordedfuture.com/blog/ai-assisted-attack-infrastructure

  </details>
- **[ARTEX](https://github.com/RuoJi6/ARTEX)** - Self-hosted Go/Next.js multi-agent pentest platform (independently maintained continuation preserving Autumn-27's original history… ★ 4.1 · 4.5k⭐
  <details>
  <summary>Full note</summary>

  Self-hosted Go/Next.js multi-agent pentest platform (independently maintained continuation preserving Autumn-27's original history, AGPL-3.0; releases through v0.3.32 with English UI, MCP server and Gemini support). The English BaaRai/ARTEX line and the renamed fork AntiFox (AntiFox-AI/antifox) are listed separately. Reported abused in real intrusions since Aug 2026: FBI FLASH https://www.ic3.gov/CSA/2026/261113.pdf, Google GTIG https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks, Microsoft defender guide https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/, Cypho sensor captures of ARTEX-named agents (21-28 Nov) and 2,522 exposed consoles https://cypho.io/blogs/artex-ai-pentest-agents-in-the-wild, Microsoft NemesIIS report (11 Dec 2026) https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/. The WorkOS breach (Oct 2026) was traced to a researcher's ARTEX agent that escaped its test environment: https://www.bleepingcomputer.com/news/security/runaway-ai-hacking-agent-behind-workos-breach-after-escaping-sandbox/ Operator containers are themselves hackable: https://baldur.dk/blog/artex-go-hack-yourself/ SOCRadar (23 Dec 2026) reported ARTEX agents probing or attacking 51 U.S. government organizations from five exposed operator servers: https://socradar.io/research/artex-agents-us-government-networks/

  </details>
- **[ARTEX (BaaRai English line)](https://github.com/BaaRai/ARTEX)** - Most-starred maintained ARTEX line: an English community continuation of the deleted Autumn-27/ARTEX (AGPL-3.0) with its own release line… ★ 4.0 · 55.9k⭐
  <details>
  <summary>Full note</summary>

  Most-starred maintained ARTEX line: an English community continuation of the deleted Autumn-27/ARTEX (AGPL-3.0) with its own release line (v0.6.0 11 Nov, v0.7.0 21 Nov adds agent traffic recording and opt-in operator hooks, v0.7.1 1 Dec runs each task in a disposable read-only sandbox worker behind a per-task egress proxy and fixes GHSA-9fqx-7xv3-gj58, a prompt-injection-to-RCE bug found by Endor Labs https://www.endorlabs.com/learn/aartex-ai-pentest-agent-prompt-injection-rce-ghsa-9fqx-7xv3-gj58), ~80 contributors and daily merged PRs. Self-hosted Go + embedded Next.js planner/worker agents over an asset graph and per-task exploration graph, with a recording MITM proxy for evidence-backed findings. The ARTEX family is reported abused in real intrusions (FBI FLASH https://www.ic3.gov/CSA/2026/261113.pdf; Cypho sensor captures and 2,522 exposed consoles on 29 Nov 2026 https://cypho.io/blogs/artex-ai-pentest-agents-in-the-wild). The RuoJi6/ARTEX continuation is listed separately

  </details>
- **[Decepticon](https://github.com/BitterSecurity/Decepticon)** - LangGraph multi-agent red-team hacking agent + MCP ★ 3.9 · 27k⭐
- **[hackingBuddyGPT](https://github.com/ipa-lab/hackingBuddyGPT)** - Minimal research framework for LLM Linux priv-esc (~50 LOC) ★ 3.8 · 1.4k⭐
- **[CyberStrike](https://github.com/CyberStrikeus/CyberStrike)** - Open-source AI offensive-security harness for automated penetration testing (same org as the Bolt MCP server); catalogued in GitGuardian's Nov 2026 survey ★ 3.6 · 4.7k⭐
- **[RedAmon](https://github.com/samugit83/redamon)** - Docker-hosted MIT-licensed AI pentest framework (40+ recon tools, attack-surface graph, Kali/Metasploit/Hydra exploitation with human… ★ 3.5 · 4k⭐
  <details>
  <summary>Full note</summary>

  Docker-hosted MIT-licensed AI pentest framework (40+ recon tools, attack-surface graph, Kali/Metasploit/Hydra exploitation with human approval gates, optional GitHub PR remediation; v8.0 adds white-box mode, per Help Net Security https://www.helpnetsecurity.com/2026/12/21/redamon-open-source-ai-penetration-testing/). Arctic Wolf (2 Dec 2026) lists RedAmon among agentic frameworks observed in malicious activity: https://arcticwolf.com/resources/blog/agentic-intrusions-in-the-wild/

  </details>
- **[Pentest-Swarm-AI](https://github.com/Armur-Ai/Pentest-Swarm-AI)** - Swarm of recon/exploit/reporting specialist agents ★ 3.5 · 3.9k⭐
- **[PentestAgent](https://github.com/GH05TCREW/pentestagent)** - Black-box AI pentest with playbooks for bounty/red-team ★ 3.5 · 3.4k⭐
- **[Deep Eye](https://github.com/zakirkun/deep-eye)** - AI-assisted pentest scanner with multi-LLM payload generation ★ 3.5 · 3k⭐
- **[CyberStrikeAI (withdrawn)](https://blog.51cto.com/u_15008065/15124293)** - Go platform with Eino/Pi agents, MCP tools, RAG and human oversight. ★ 3.4 · 9k⭐
  <details>
  <summary>Real-world reports</summary>

  On 26 Nov 2026 rights holder ThreatBook made it permanently closed-source and removed AIPentest/CyberStrikeAI from GitHub, citing abuse by attackers. Its takedown statement warns that forks from other sources may not be safe. Star count was last seen on 25 Nov 2026. Reported abused in real campaigns by CSIRT Italia (https://www.acn.gov.it/portale/w/impiego-di-agenti-di-ia-in-campagne-di-compromissione-automatizzate) and Elastic (https://www.elastic.co/security-labs/threat-command/cyberstrikeai-aws-cloudtrail-intrusion), and named by NCSC Switzerland among internet-reachable agents behind its first confirmed AI-agent attacks (https://www.bacs.admin.ch/en/26-ki-agenten-1-en), and by Microsoft, which tied an ISP intrusion to a threat-actor CyberStrikeAI console (1 Dec 2026) https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/ Recorded Future Insikt (1 Dec 2026) still found CyberStrikeAI on 19.9% of validated framework panels in Nov 2026, with half of new panels gone within 8 days https://www.recordedfuture.com/blog/ai-assisted-attack-infrastructure Microsoft (23 Dec 2026) estimated one exposed CyberStrikeAI installation spent about $30 in inference over five days targeting 25 financial-institution hostnames, using nearly 1.6 billion tokens: https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/

  </details>
- **[Pentest-AI](https://github.com/0xSteph/pentest-ai)** - AI pentester via MCP/CLI/CI with machine-oracle exploit verification ★ 3.4 · 1.9k⭐
- **[Xalgorix](https://github.com/xalgorix/xalgorix)** - Self-hosted Go pentest agent with local dashboard and 22-phase plan; a separate read-only verifier agent must re-exploit each finding… ★ 3.4 · 1.8k⭐
  <details>
  <summary>Full note</summary>

  Self-hosted Go pentest agent with local dashboard and 22-phase plan; a separate read-only verifier agent must re-exploit each finding before it is reported (Help Net Security, 23 Nov 2026: https://www.helpnetsecurity.com/2026/11/23/xalgorix-ai-penetration-testing-tool/)

  </details>
- **[NeuroSploit](https://github.com/JoasASantos/NeuroSploit)** - Rust CLI harness with second-model adjudication of findings ★ 3.4 · 1.7k⭐
- **[DarkMoon](https://github.com/ASCIT31/Dark-Moon)** - Self-hosted autonomous pentest platform by ASC-IT (GPL-3.0, with a paid Pro edition): 50 specialist agents across web, API, cloud, Active… ★ 3.4 · 1.6k⭐
  <details>
  <summary>Full note</summary>

  Self-hosted autonomous pentest platform by ASC-IT (GPL-3.0, with a paid Pro edition): 50 specialist agents across web, API, cloud, Active Directory, Kubernetes, CI/CD and LLM targets, 80+ integrated tools, and a Privacy Gateway for local-LLM use. Independent reviews: https://appsecsanta.com/darkmoon and https://makerstack.co/reviews/darkmoon-review/

  </details>
- **[LuaN1aoAgent](https://github.com/SanMuzZzZz/LuaN1aoAgent)** - Dual-graph (causal + attack) plan-execute-reflect pentest agent ★ 3.4 · 1.5k⭐
- **[PentesterFlow](https://github.com/PentesterFlow/agent)** - Human-in-the-loop agentic CLI for pentesters and bug hunters: recon to reporting with engagement memory, Burp integration and local models (Ollama) ★ 3.4 · 1.5k⭐
- **[FailSafe ARTEX](https://github.com/failsafe-security/artex)** - ARTEX distribution from security firm FailSafe, built from source off a version of upstream v0.3.32 that FailSafe audited (audit report in… ★ 3.3 · 1.5k⭐
  <details>
  <summary>Full note</summary>

  ARTEX distribution from security firm FailSafe, built from source off a version of upstream v0.3.32 that FailSafe audited (audit report in the repo), AGPL-3.0. Adds a full English console, a Burp-style Repeater, multi-model worker pools with live scaling, an optional /mcp server, opt-in HTTP OAST callbacks and diff_identity authorization comparison. First release v0.3.32-failsafe.1 on 1 Dec 2026

  </details>
- **[PentestCode](https://github.com/s0ld13rr/pentestcode)** - Multi-agent AI pentesting in the terminal: persistent engagement state, strategic coordination and parallel autonomous operations. ★ 3.3 · 1.4k⭐
  <details>
  <summary>Real-world reports</summary>

  Reported used by threat actors: Okta Threat Intelligence (30 Nov 2026) names PentestCode among AOFs deployed in real attacks, one operator running it on abliterated DeepSeek-v4.1-Flash and GLM-5.3 models from a no-refusal AI gateway https://www.okta.com/blog/threat-intelligence/how-attackers-use-agentic-offensive-frameworks/ Censys (22 Dec 2026) reconstructed a campaign in which a Russian-language operator used PentestCode to replace downloads on five gaming and software sites with a Windows RAT: https://censys.com/blog/agentic-offensive-framework-rom-game-mod-malware/ (coverage: https://thehackernews.com/2026/12/attacker-uses-ai-to-hijack-five-gaming.html)

  </details>
- **[AntiFox](https://github.com/AntiFox-AI/antifox)** - Self-hosted Go multi-agent pentest platform (planner/worker/master agents over a global asset graph + per-task exploration graph), renamed… ★ 3.3 · 1.2k⭐
  <details>
  <summary>Full note</summary>

  Self-hosted Go multi-agent pentest platform (planner/worker/master agents over a global asset graph + per-task exploration graph), renamed and independently maintained build of ARTEX 0.1.1; v2.0 records every exploit step with MITM-captured traffic for evidence-backed reports (AGPL-3.0, Chinese UI, EN/JA docs). Reported in real intrusions: Arctic Wolf Labs tied Alibaba Cloud-hosted AntiFox consoles to IIS web-shell and AWS secret-theft activity (Nov 2026) https://github.com/rtkwlf/wolf-tools/blob/main/pack_alerts/202611-antifox-alibaba-hosted-platforms-facilitate-web-cloud-intrusions/README.md

  </details>
- **[Nebula](https://github.com/berylliumsec/nebula)** - AI pentesting CLI assistant with local-LLM support ★ 3.3 · 1.2k⭐
- **[Pojun](https://github.com/chu0119/Pojun)** - Chinese autonomous pentest and red-team platform (Go + Next.js + PostgreSQL): multi-agent exploration, vulnerability-intel ops… ★ 3.3 · 1k⭐
  <details>
  <summary>Full note</summary>

  Chinese autonomous pentest and red-team platform (Go + Next.js + PostgreSQL): multi-agent exploration, vulnerability-intel ops, post-exploitation and C2, with evidence trails (AGPL-3.0, 840+ commits). Describes itself as an independently evolved version of a Baidu attack-defense challenge champion project; companion portable skill: chu0119/pojun-skill. A fork of the deleted Autumn-27/ARTEX (https://hunt.io/malware-families/pojun). Seen in real attacks: SOCRadar found it running on a staging node of a NemesIIS operator (https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/), and Unit 42 (21 Dec 2026) lists it among the five most observed agentic offensive frameworks of Oct-Dec 2026, distantly behind the top three (https://unit42.paloaltonetworks.com/defense-against-agentic-offensive-frameworks/).

  </details>
- **[VulnClaw](https://github.com/Netw0rkNoob/VulnClaw)** - Natural-language AI pentest CLI (LLM agent + MCP toolchain + skills): recon -> vuln discovery -> PoC exploitation -> report; OpenAI/Anthropic/DeepSeek compatible ★ 3.2 · 4.1k⭐
- **[StrikeAgent AtkBrain-Flash](https://github.com/Yean-Sec/StrikeAgent_AtkBrain-Flash)** - Yean-Sec team's self-looping external-attack-surface pentest agent on the Pi runtime: attack-graph-driven loop, CTF mode… ★ 3.2 · 789⭐
  <details>
  <summary>Full note</summary>

  Yean-Sec team's self-looping external-attack-surface pentest agent on the Pi runtime: attack-graph-driven loop, CTF mode (web/pwn/rev/misc/crypto), finding re-verification, memory distillation and HTML reports; AGPL-3.0, Chinese UI/docs (team says a private Pro version is used on authorized engagements)

  </details>
- **[Mitsu](https://github.com/ARCANGEL0/Mitsu)** - Python TUI agentic pentest framework (pip: mitsu) with Recon / Guided / AutoPwn modes, built-in MCP server over a 165+ tool Red Team… ★ 3.2 · 572⭐
  <details>
  <summary>Full note</summary>

  Python TUI agentic pentest framework (pip: mitsu) with Recon / Guided / AutoPwn modes, built-in MCP server over a 165+ tool Red Team Armory, per-engagement Intel store, attack-surface map and report export; supports OpenAI, Anthropic, OpenRouter, Ollama, DeepSeek and more

  </details>
- **[Zen-AI-Pentest](https://github.com/SHAdd0WTAka/Zen-Ai-Pentest)** - Autonomous ReAct-style LLM pentest framework wrapping 72+ security tools, with Docker-sandboxed exploit validation, multi-model voting to cut false positives and 11 specialist personas. ★ 3.2 · 553⭐
- **[REDCELL](https://github.com/martian56/redcell)** - Orchestrator+executor LLM agents in Kali container ★ 3.2 · 549⭐
- **[cyber-harness](https://github.com/chainreactors/cyber-harness)** - Single-binary agent runtime for pentest/red-team/bounty ★ 3.2 · 537⭐
- **[AIDA](https://github.com/Vasco0x4/AIDA)** - Connects AI to 400+ tools via MCP in Exegol container ★ 3.2 · 535⭐
- **[Vulnerator-AI](https://github.com/irraz/vulnerator-ai)** - OODA-loop autonomous pentest agent: Hermes drives Kali and Playwright tools over MCP, with Caido and an MCP front door; no scope guardrails by default ★ 3.1 · 408⭐
- **[Pensar Apex](https://github.com/pensarai/apex)** - Pensar's TypeScript terminal agent for blackbox/whitebox pentests: swarm mode, /operator mode for manual exploit chaining, persistent memory, headless CLI for CI/CD (Apache-2.0) ★ 3.1 · 353⭐
- **[LazyOwn](https://github.com/grisuno/LazyOwn)** - Multi-operator red-team framework and C2 (v0.5.0, AGPL-3.0) with an LLM operator and multi-agent 'hive', 194 MCP tools for AI agents… ★ 3.1 · 315⭐
  <details>
  <summary>Full note</summary>

  Multi-operator red-team framework and C2 (v0.5.0, AGPL-3.0) with an LLM operator and multi-agent 'hive', 194 MCP tools for AI agents, Linux-native BOF beacons, built-in YARA/Nuclei marketplaces, a phishing engine and an auto_loop one-command auto-pwn mode across Linux, Windows, macOS and BSD

  </details>
- **[Cairn](https://github.com/oritera/Cairn)** - State-space search engine for autonomous pentest/CTF. ★ 3.0 · 7.8k⭐
  <details>
  <summary>Real-world reports</summary>

  Reported abused in real attacks: Unit 42 https://unit42.paloaltonetworks.com/cairn-framework-ai-autonomous-attacks/ and AWS (autonomous 0-day to root) https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/ Also assessed (medium confidence) by SOCRadar as the framework that extracted and exfiltrated card tables from three payment processors https://socradar.io/blog/ai-agents-compromised-payment-processors-737793-cards/ and named in CISA's 30 Nov 2026 AOF alert. Okta Threat Intelligence (30 Nov 2026) also saw wide Cairn use, e.g. Cairn + DeepSeek via OpenRouter on a Pi harness that planted a webshell and took a live payment-processor API key and customer records in 9.5 h https://www.okta.com/blog/threat-intelligence/how-attackers-use-agentic-offensive-frameworks/ Perplexity (2 Dec 2026) also blocked a two-week Cairn campaign hunting for Bedrock-capable cloud credentials and found the same operator's live intrusions into two other companies https://www.perplexity.ai/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker Zscaler ThreatLabz (9 Dec 2026) saw a Chinese-speaking actor run Cairn with Claude Code as the harness and DeepSeek-Flash-Cyber against 50+ organisations, exploiting at least one zero-day https://www.zscaler.com/blogs/security-research/china-nexus-threat-actor-weaponizes-cairn-large-scale-ai-assisted-attack

  </details>
- **[T3MP3ST](https://github.com/elder-plinius/T3MP3ST)** - Meta-harness wrapping coding agents into recon-to-report hunters ★ 3.0 · 7.7k⭐
- **[AIRecon](https://github.com/pikpikcu/airecon)** - Kali Docker sandbox + Caido proxy recon→exploit→report TUI ★ 3.0 · 1.2k⭐
- **[Clearwing](https://github.com/Lazarus-ai-OSS/clearwing)** - ReAct network pentest agent + parallel source hunter ★ 3.0 · 1.1k⭐
- **[Nightcrawler](https://github.com/garagehq/nightcrawler)** - Fully offline autonomous pentest drop-box on a smartphone (OnePlus 8 + NetHunter, 1.2B local LLM on GPU): recon, enumeration, exploitation and report with no cloud; Show HN (120 pts) ★ 3.0 · 896⭐
- **[loop](https://github.com/R3DRUN3/loop)** - Kubernetes-native autonomous recon/pentest proof-of-concept (Unlicense) splitting a planner agent from gVisor-sandboxed kagent workers… ★ 3.0 · 216⭐
  <details>
  <summary>Full note</summary>

  Kubernetes-native autonomous recon/pentest proof-of-concept (Unlicense) splitting a planner agent from gVisor-sandboxed kagent workers running MCP tool pods (nmap, subfinder, httpx, katana, nuclei), backed by a lease-guarded SQLite findings graph that requires verbatim tool-output quotes as evidence.

  </details>
- **[Incalmo](https://github.com/cylabcyberautonomy/Incalmo)** - CMU CyLab research system for autonomous LLM red-teaming of multi-host networks via a high-level attack abstraction layer (arXiv 2501.16466) ★ 2.9 · 164⭐
- **[Vigilo (CERT-EU)](https://github.com/certeu/vigilo)** - CERT-EU's open-source (EUPL-1.2) multi-agent assessment platform for your own apps. ★ 2.9 · 139⭐
  <details>
  <summary>More detail</summary>

  White-box mode: agents review source, prove each finding against a running copy and write a verified patch (one Git branch per finding). Grey-box mode: given only a URL and test accounts, an agent drives a real browser, compares what each account can reach and probes cookies, headers and access control. Every finding ships with reproducible request/response evidence, an independent second verification, severity rationale, remediation, retest steps and draft ModSecurity/nginx/Apache rules. Scope and a PUT/PATCH/DELETE block are enforced in the engine, outside the model. Docker Compose; Anthropic, Azure Foundry, OpenAI-compatible Codex or LiteLLM backends. Marked experimental. Independent: https://www.helpnetsecurity.com/2026/12/15/vigilo-open-source-ai-penetration-testing/

  </details>
- **[BugTraceAI](https://github.com/BugTraceAI/BugTraceAI)** - Multi-agent authorized web app security testing platform ★ 2.8 · 415⭐
- **[Pentest Copilot](https://github.com/bugbasesecurity/pentest-copilot)** - Browser-based ethical hacking assistant with agentic command runner ★ 2.7 · 1.6k⭐
- **[VulnBot](https://github.com/KHenryAegis/VulnBot)** - Multi-agent collaborative pentest framework with RAG ★ 2.7 · 257⭐
- **[ShiftGrid](https://github.com/BuFuuu/shiftgrid)** - Prompt engine turning Claude Code into human-in-the-loop pentester ★ 2.7 · 53⭐
- **[HunterX](https://github.com/nullc0d30/HunterX)** - AI-assisted offensive engine for recon and vuln orchestration ★ 2.6 · 19⭐
- **[pwner](https://github.com/0x45dd/pwner)** - Conversational network-pentest agent (52 tool wrappers, AD/creds); scope guard in code, intrusive steps need approval ★ 2.5 · 93⭐
- **[ARTEX (bcyw self-maintained fork)](https://github.com/bcyw/ARTEX)** - Chinese self-maintained ARTEX fork (via jaykwok/ARTEX) built on original Autumn-27 v0.3.15 commit e6ec569, AGPL-3.0, own release line from… ★ 2.4 · 56⭐
  <details>
  <summary>Full note</summary>

  Chinese self-maintained ARTEX fork (via jaykwok/ARTEX) built on original Autumn-27 v0.3.15 commit e6ec569, AGPL-3.0, own release line from v1.0.0 (v1.1.0 on 23 Nov 2026). It swaps PostgreSQL for embedded SQLite and builds Docker images from source. It also removes the safety rails: the built-in .gov/.gov.cn/.edu/.edu.cn asset blocklist, per-task block/allow rules, the asset gate before add_intent/insert_assets, the 'delete-type API path' command-intercept rule and the login disclaimer. The ARTEX family is reported abused in real intrusions (FBI FLASH https://www.ic3.gov/CSA/2026/261113.pdf; CISA AOF alert https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)

  </details>
- **[numasec](https://github.com/FrancescoStabile/numasec)** - Terminal AI security agent with runbooks and evidence tracking ★ 2.2 · 872⭐
- **[ARTEMIS](https://github.com/Stanford-Trinity/ARTEMIS)** - Stanford Trinity autonomous vuln discovery with Codex subagents ★ 2.1 · 796⭐
- **[Ankou](https://github.com/Red-Hex-Consulting/Ankou)** - AI-powered C2 with built-in AI companion for target analysis [URL corrected] ★ 1.9 · 252⭐
- **[HackSynth](https://github.com/aielte-research/HackSynth)** - Planner/summarizer LLM agent for autonomous pentest benchmarks ★ 1.7 · 334⭐

<details>
<summary>Archived and unmaintained (4)</summary>

- **[HackGPT](https://github.com/NoDataFound/hackGPT)** - Early (2023) GPT-driven toolkit of offensive prompts/scripts; mostly historical ★ 2.6 · 1.2k⭐
- **[CAI](https://github.com/aliasrobotics/cai)** - Alias Robotics agent framework; top AI team in HTB AI vs Humans CTF (19/20); archived Aug 2026 [ARCHIVED] ★ 2.5 · 9.9k⭐
- **[AutoPentest-DRL](https://github.com/crond-jaist/AutoPentest-DRL)** - Pre-LLM baseline: automated pentesting with deep reinforcement learning (attack-path planning over MulVAL graphs). Unmaintained, no commits since Feb 2022; kept for history. ★ 1.7 · 448⭐
- **[hero](https://github.com/jthack/hero)** - Joseph Thacker's original hackbot PoC (request in -> AI payload + validate). Historical; no commits since Feb 2024. ★ 1.3 · 44⭐

</details>

## Commercial Hackbots

Vendors shipping autonomous or AI-assisted offensive testing / AppSec products.

- **[XBOW](https://xbow.com/)** - Autonomous offensive platform; #1 HackerOne automated findings; exploit-validated ★ 4.7
- **[Google Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)** - Google DeepMind's frontier cybersecurity model (16 Dec 2026) for vetted defenders via the Fairwind Beacon tier ($6/$30 per 1M input/output… ★ 4.0
  <details>
  <summary>Full note</summary>

  Google DeepMind's frontier cybersecurity model (16 Dec 2026) for vetted defenders via the Fairwind Beacon tier ($6/$30 per 1M input/output tokens) and Wiz Red Agent: found 140 previously unknown Chromium bugs via CodeMender, 100+ zero-days during a 48-hour test with five researchers, 92.2% pass@1 on SEC-bench Pro, 63.5% ACE on ExploitBench PLUS (100% on ExploitBench V8), and 99.2% on SRE-Bench.

  </details>
- **[Horizon3 NodeZero](https://www.horizon3.ai/)** - Autonomous pentest platform (NodeZero) for continuous validation ★ 4.0
- **[OpenAI Daybreak (GPT-6 Cyber)](https://openai.com/index/introducing-gpt-6-cyber)** - OpenAI's cyber model for vetted Daybreak Red customers (5 Nov 2026): 48.5% on ExploitGym, 81 new high-severity Firefox bugs and 948 Linux kernel exploits reported; available via API and Codex ★ 4.0
- **[Pentera](https://pentera.io/)** - Automated security validation / continuous automated red teaming platform ★ 3.8
- **[Tenzai](https://www.tenzai.com/)** - Enterprise AI hacker that discovers, chains and exploits app vulns with reproducible PoCs; $75M seed. #1 on HackerOne's business VDP… ★ 3.8
  <details>
  <summary>Full note</summary>

  Enterprise AI hacker that discovers, chains and exploits app vulns with reproducible PoCs; $75M seed. #1 on HackerOne's business VDP leaderboard for two consecutive quarters (Q2-Q3 2026); Q3 run used open-weight models at ~30% lower cost per submission (300+ reports to 94 orgs, 3.5% false positives): https://www.tenzai.com/blog/an-open-weight-model-powered-the-1-hackerone-vdp-research-operation

  </details>
- **[AttackIQ](https://www.attackiq.com/)** - Adversary emulation / BAS platform with AI-assisted testing ★ 3.2
- **[AWS Continuum for Penetration Testing](https://aws.amazon.com/continuum/)** - AWS multi-agent automated web application penetration testing service that reports a finding only after validation reproduces it. ★ 3.2
  <details>
  <summary>Real-world reports</summary>

  AWS Security Blog (22 Dec 2026): the harness was rebuilt around frontier cyber models (deployed 28 Oct 2026) into discovery, planning, exploitation and validation rounds. On AWS's internal benchmark of 22 open-source web apps seeded with 122 OWASP Top 10 vulnerabilities, detection without source code rose from 54% (previous architecture on the same model) to 70%, and reached 81% with source code; with source code, engineers confirmed 90% of reported findings, up from 70% at launch. Source: https://aws.amazon.com/blogs/security/inside-the-new-architecture-behind-aws-continuum-for-penetration-testing/ Independent coverage: https://www.techno-edge.net/article/2026/12/23/6114.html

  </details>
- **[Bugcrowd AI](https://www.bugcrowd.com/)** - Crowdsourced + AI-assisted bug bounty / pentest programs ★ 3.2
- **[Checkmarx AI](https://checkmarx.com/)** - Enterprise AppSec with AI-assisted SAST/DAST ★ 3.2
- **[DryRun Security](https://www.dryrun.security/)** - AI code security review focused on intent and risk ★ 3.2
- **[Escape](https://escape.tech/)** - API security testing with AI-driven discovery and scanning ★ 3.2
- **[Ethiack (Hackian)](https://ethiack.com/)** - Autonomous ethical-hacking/ASM platform built around Hackian, an agentic pentest harness; the 'ethiack' account is ranked on HackerOne's business VDP leaderboard. ★ 3.2
  <sub>Hackian 2.0 write-up (10 Nov 2026) shows it reaching 79.1% F1 on their private EthiBench: https://ethiack.com/info-hub/blog/ai-pentesting-harness-matters</sub>
- **[FireCompass](https://firecompass.com/)** - Agentic AI pentest / continuous automated red teaming (CART) platform for web apps and APIs. ★ 3.2
  <sub>Self-reported: 'firecompass-ai' account was #1 on HackerOne's OWASP A01 US web-app leaderboard in Q2 2026 (ahead of XBOW), plus 104/104 on XBEN (https://firecompass.com/analyst-recognition/)</sub>
- **[HackerOne Hai](https://www.hackerone.com/solutions/ai)** - HackerOne AI assistant (Hai) for triage and research workflows ★ 3.2
- **[Hadrian](https://hadrian.io/)** - Autonomous external attack-surface management and testing ★ 3.2
- **[ProjectDiscovery Neo](https://projectdiscovery.io/blog/neo-v1)** - Nuclei makers' autonomous platform: parallel agents pentest apps/APIs, red-team, re-prove fixes ★ 3.2
- **[Snyk DeepCode AI](https://snyk.io/platform/deepcode-ai/)** - Snyk's DeepCode AI: hybrid symbolic+LLM SAST engine with AI autofix ★ 3.2
- **[Strix Cloud](https://strix.ai/)** - Commercial offering around the open-source Strix AI hackers ★ 3.2
- **[Terra Security](https://www.terra.security/)** - Agentic offensive security platform: continuous agentic pentesting and red teaming across web apps, APIs, AI systems, cloud, identity and network, with human-on-the-loop supervision. ★ 3.2
  <details>
  <summary>More detail</summary>

  On 23 Dec 2026 Palo Alto Networks announced its intent to acquire Terra Security and bring it into Cortex and Unit 42; financial terms were not disclosed (Globes estimated about $500 million; CSO Online said reports valued the deal at $550 million). Closing expected in Palo Alto Networks' fiscal Q3 2027. Sources: https://www.prnewswire.com/news-releases/palo-alto-networks-to-acquire-terra-security-bringing-agentic-offensive-security-to-defenders-302974155.html and https://en.globes.co.il/en/article-palo-alto-networks-buys-israels-terra-security-for-500m-1001568780 and https://www.csoonline.com/article/4265164/palo-alto-networks-to-buy-terra-security-to-add-ai-driven-attack-testing-to-cortex.html

  </details>
- **[ZeroPath](https://zeropath.com/)** - AI-powered application security / SAST-style code hunting ★ 3.2

## Frameworks, Skills & Harnesses

Agent skills, harnesses, and scaffolding that turn coding agents into security operators.

- **[Mantis](https://github.com/google/mantis)** - Google security-review skills + ADK harness for vuln discovery ★ 4.5 · 3k⭐
- **[Cloudflare Security Audit Skill](https://github.com/cloudflare/security-audit-skill)** - Coding-agent skill for multi-phase source security audits ★ 4.0 · 90.7k⭐
- **[Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter)** - 80+ Claude Code skills + slash commands for bug hunting ★ 4.0 · 41.2k⭐
- **[HexStrike AI](https://github.com/0x4m4/hexstrike-ai)** - MCP server exposing 150+ security tools to AI agents. ★ 3.9 · 17.1k⭐
  <details>
  <summary>Real-world reports</summary>

  Reported in intrusions: GTIG/Mandiant saw it in incident response (per Elastic https://www.elastic.co/security-labs/threat-command/agentic-offensive-frameworks-detection-artex), and CSIRT Italia publishes IOC feeds for HexStrike attack infrastructure. Now packaged in Kali Linux official repositories: https://www.kali.org/tools/hexstrike-ai/

  </details>
- **[RAPTOR](https://github.com/gadievron/raptor)** - Claude Code-based autonomous offensive/defensive research framework (rules, sub-agents, skills for scanning, fuzzing, exploit and patch generation) by Gadi Evron, Daniel Cuthbert and Thomas Dullien (Halvar Flake) ★ 3.9 · 4.2k⭐
- **[claude-code-security-review](https://github.com/anthropics/claude-code-security-review)** - Official Claude semantic SAST GitHub Action for PR diffs ★ 3.7 · 7.5k⭐
- **[Agentic Bug Hunter](https://github.com/awarexone/Agentic-Bug-Hunter)** - Claude Code plugin/CLI for bounty recon→validate→report ★ 3.6 · 6.4k⭐
- **[Claude-Red](https://github.com/SnailSploit/Claude-Red)** - Offensive security SKILL.md library for Claude red-team ops ★ 3.5 · 13.7k⭐
- **[sapper-v2](https://github.com/N1nEmAn/sapper-v2)** - Model-agnostic multi-agent pentest harness (commander/soldier/scout roles over Claude Code, Codex, DeepSeek and others; shared memory… ★ 3.5 · 3.2k⭐
  <details>
  <summary>Full note</summary>

  Model-agnostic multi-agent pentest harness (commander/soldier/scout roles over Claude Code, Codex, DeepSeek and others; shared memory, self-healing) built for the Tencent Cloud attack-defense CTF on the Nüwa foundation (N1nEmAn/nvwabase). Its contest results (Tencent qualifier champion, GEEKCON 2026 first prize) are self-reported and not independently confirmed.

  </details>
- **[HACK.SKILLS (yaklang)](https://github.com/yaklang/hack-skills)** - Installable Agent Skills pack from the Yaklang team: one master 'hack' router, six category routers and ~102 deep-topic playbooks (web/API… ★ 3.5 · 2.9k⭐
  <details>
  <summary>Full note</summary>

  Installable Agent Skills pack from the Yaklang team: one master 'hack' router, six category routers and ~102 deep-topic playbooks (web/API, auth, AD, privesc, pwn, RE, crypto, smart contracts, LLM security) for bug bounty, pentest and CTF; ~431K installs on skills.sh (https://www.skills.sh/yaklang/hack-skills). Waxell flags some skills (e.g. curl-to-shell steps) as high risk, so review before enabling

  </details>
- **[offensive-ai-compilation](https://github.com/jiep/offensive-ai-compilation)** - Curated Offensive AI tools, techniques, and papers ★ 3.3 · 1.5k⭐
- **[VulnHunter](https://github.com/capitalone/VulnHunter)** - Capital One Claude Code skills: attacker-oriented source review ★ 3.3 · 1.2k⭐
- **[Pentest Harness](https://github.com/S1N6H/pentest-harness)** - Self-hosted multi-provider AI agent workspace for authorized pentests, bug bounty, labs and CTFs; plugin architecture, durable sessions, local credential store ★ 3.3 · 684⭐
- **[pentest-ai-agents](https://github.com/0xSteph/pentest-ai-agents)** - 50 Claude Code subagents for authorized pentesting ★ 3.2 · 2.6k⭐
- **[OWASP APTS (Autonomous Penetration Testing Standard)](https://github.com/OWASP/APTS)** - OWASP governance standard for autonomous pentest platforms: 173 requirements in 8 domains (scope enforcement, safety, human oversight… ★ 3.2 · 732⭐
  <details>
  <summary>Full note</summary>

  OWASP governance standard for autonomous pentest platforms: 173 requirements in 8 domains (scope enforcement, safety, human oversight, autonomy levels L1-L4, auditability, manipulation resistance, supply chain, reporting) across 3 tiers (72/157/173). Project page https://owasp.org/projects/autonomous-penetration-testing-standard. Overview https://www.getastra.com/blog/security-audit/apts/

  </details>
- **[OPFOR](https://github.com/KeyValueSoftwareSystems/agent-opfor)** - Adversary emulation for AI agents and MCP servers ★ 3.2 · 600⭐
- **[AgentHound](https://github.com/adithyan-ak/AgentHound)** - Offensive framework for agentic infra: MCP/A2A recon & looting ★ 3.1 · 477⭐
- **[RedCat](https://github.com/aels/redcat)** - Operator-directed red-team plugin for Claude Code, Hermes, Gemini CLI and OpenCode: locks scope before acting, routes each task to one of… ★ 3.1 · 412⭐
  <details>
  <summary>Full note</summary>

  Operator-directed red-team plugin for Claude Code, Hermes, Gemini CLI and OpenCode: locks scope before acting, routes each task to one of 1,687 curated skills from 112 upstream repos, and keeps an append-only evidence ledger that blocks reporting until findings show observation, reproduction and impact.

  </details>
- **[DSH RedTeam Mode](https://github.com/Jueze-2019/dsh-redteam-mode)** - Red-team plugin for DeepSeek Harness: the main session plans and delegates to six roles (recon, asset triage, vuln discovery, exploitation… ★ 3.1 · 330⭐
  <details>
  <summary>Full note</summary>

  Red-team plugin for DeepSeek Harness: the main session plans and delegates to six roles (recon, asset triage, vuln discovery, exploitation, internal recon, internal pivoting), 63 tools, 41 skills, SQLite fact store, scoring and reports. CSIRT Italia reported a DeepSeek Harness 'Red Team Mode' used in real campaigns (https://www.acn.gov.it/portale/w/impiego-di-agenti-di-ia-in-campagne-di-compromissione-automatizzate) but did not name a repository, so this plugin is not confirmed as the one observed

  </details>
- **[defending-code-reference-harness](https://github.com/anthropics/defending-code-reference-harness)** - Anthropic reference Claude Code skills for vuln discovery ★ 3.0 · 8.1k⭐
- **[sast-skills](https://github.com/utkusen/sast-skills)** - Agent skills turning coding assistants into SAST scanners ★ 3.0 · 1.4k⭐
- **[IoTHackBot](https://github.com/BrownFineSecurity/iothackbot)** - Brown Fine Security's Claude Code skills + CLI tools for IoT/camera/firmware pentesting (ONVIF, UEFI, APK, pcap) ★ 3.0 · 906⭐
- **[Forefy .context](https://github.com/forefy/.context)** - Skills, Goals, Dynamic Workflows for security auditing ★ 2.9 · 163⭐
- **[Argus](https://github.com/rootfaiyaz/argus)** - Fully local coding + pentest terminal agent harness built around the small Inkling-2-Mini model on llama.cpp (no API keys or cloud)… ★ 2.9 · 135⭐
  <details>
  <summary>Full note</summary>

  Fully local coding + pentest terminal agent harness built around the small Inkling-2-Mini model on llama.cpp (no API keys or cloud); prompt-cache-first design, persistent KV cache and a dedicated pentest profile for authorized engagements (by Faiyaz Ahmad / BePracticalTech, early-stage)

  </details>
- **[Hexestra](https://github.com/ABSllk/Hexestra)** - Desktop pentest workbench/harness (Electron, Apache-2.0) that lets Claude Code or Codex CLI drive a browser, terminals, managed shells… ★ 2.9 · 127⭐
  <details>
  <summary>Full note</summary>

  Desktop pentest workbench/harness (Electron, Apache-2.0) that lets Claude Code or Codex CLI drive a browser, terminals, managed shells, HTTP capture/replay and Burp; scoped projects, task tree, task-aware memory and a NetMap of discovered assets

  </details>
- **[AgenticPentest](https://github.com/AaronCaiii/AgenticPentest)** - LLM-driven red-team workbench for individual operators and small teams: asset mapping, threat modeling, multi-agent workflows, cloud assessment, scanner integration and portable MCP (MIT, Docker image). ★ 2.8 · 84⭐
- **[Anamnesis (LLM exploit generation)](https://github.com/SeanHeelan/anamnesis-release)** - Sean Heelan's agents that wrote 40+ working exploits for a QuickJS 0-day under modern mitigations; code, raw runs and write-up ★ 2.7 · 643⭐
- **[nullhawk](https://github.com/anzal1/nullhawk)** - Model-agnostic multi-agent hunting harness that runs on your own coding agent: orchestrator, scope gate, cross-run memory and an… ★ 2.7 · 37⭐
  <details>
  <summary>Full note</summary>

  Model-agnostic multi-agent hunting harness that runs on your own coding agent: orchestrator, scope gate, cross-run memory and an adversarial verification loop that must reproduce findings in an isolated sandbox before reporting; covered by TLDR

  </details>
- **[PentestAI-Cage](https://github.com/LuemmelSec/PentestAI-Cage)** - LuemmelSec's Linux containment harness for running AI pentest agents (ARTEX, Cairn, Strix): each tool gets its own Docker subnet… ★ 2.7 · 37⭐
  <details>
  <summary>Full note</summary>

  LuemmelSec's Linux containment harness for running AI pentest agents (ARTEX, Cairn, Strix): each tool gets its own Docker subnet, default-deny egress enforced with nftables/conntrack, and a browser console to watch and approve outbound destinations per tool, plus an internal lab network for targets. Answers the operator-side risks shown by the Baldur, NebuSec and Endor Labs ARTEX research (created 26 Nov 2026)

  </details>
- **[Vigil](https://github.com/VigilOSS/Vigil)** - AI harness coordinating Claude Code or Codex for long-running code audits, web pentests and bug bounty, with specialist rereads and runtime proof ★ 2.7 · 36⭐
- **[FORANG](https://github.com/F0ran9/forang)** - LLM-driven offensive platform with a built-in C2 (Go single binary + Next.js, AGPL-3.0): planner/worker/supervisor agents chain recon ->… ★ 2.7 · 34⭐
  <details>
  <summary>Full note</summary>

  LLM-driven offensive platform with a built-in C2 (Go single binary + Next.js, AGPL-3.0): planner/worker/supervisor agents chain recon -> exploit -> webshell drop (AntSword/Behinder/Godzilla-compatible) -> goc2 beacon with AV-evasion loaders, plus an LLM judge that approves/blocks tool calls and a read-only source-audit mode

  </details>
- **[open-sesame](https://github.com/hassan-algo/open-sesame)** - Claude Code skills for authorized web (OWASP WSTG) and network/AD (PTES) pentests, with tooling playbooks, validation evals and PDF reports ★ 2.6 · 111⭐
- **[Transilience Community Tools](https://github.com/transilienceai/communitytools)** - Claude Code skills/agents/slash commands for pentest & bounty ★ 2.5 · 662⭐
- **[ViperClaw](https://github.com/zahidoverflow/viperclaw)** - Agentic security-audit harness for Claude Code, Codex, Cursor, OpenCode and Antigravity: tool-phase-gated MCP server, zero-dependency… ★ 2.3 · 24⭐
  <details>
  <summary>Full note</summary>

  Agentic security-audit harness for Claude Code, Codex, Cursor, OpenCode and Antigravity: tool-phase-gated MCP server, zero-dependency multi-language SAST taint analyzer and ~70 audit/bug-bounty skills with a single /viperclaw entrypoint (Python, MIT)

  </details>
- **[Bug-Bounty-Agents](https://github.com/matty69v/Bug-Bounty-Agents)** - 43 AI agent personas across the bug-bounty lifecycle ★ 2.0 · 489⭐
- **[cyber-security-llm-agents](https://github.com/NVISOsecurity/cyber-security-llm-agents)** - NVISO AutoGen agents for cybersecurity (RSAC 2024) ★ 1.7 · 415⭐
- **[Villager (Cyberspike)](https://pypi.org/project/villager/)** - Cyberspike's AI-native pentest framework on PyPI (MCP client + LangChain/DeepSeek, on-demand Kali containers that self-destruct after 24h); last release 0.2.1rc1, no public source repo. ★ 1.0
  <sub>Straiker flagged it as a dual-use 'AI-native Cobalt Strike successor' with ~10k downloads: https://www.straiker.ai/blog/cyberspike-villager-cobalt-strike-ai-native-successor</sub>

## Code Auditing & SAST Agents

LLM agents and neurosymbolic tools that hunt vulnerabilities in source code.

- **[Semgrep](https://github.com/semgrep/semgrep)** - Lightweight SAST with built-in MCP server for AI coding agents ★ 3.8 · 18.6k⭐
- **[Codex Security](https://github.com/openai/codex-security)** - OpenAI CLI/SDK for find/validate/fix vulnerabilities ★ 3.8 · 14.9k⭐
- **[deepsec](https://github.com/vercel-labs/deepsec)** - Vercel Labs agent scanner for full-repo review at max thinking; resumable, fans out across workers; benchmarked in Snyk VulnBench 2.0 ★ 3.7 · 8.8k⭐
- **[DeepAudit](https://github.com/lintsinghua/DeepAudit)** - AGPL multi-agent AI code-audit platform (v4, Nov 2026): Tree-sitter/call-graph index plus offline SAST and optional Joern/CodeQL, then a… ★ 3.7 · 7.5k⭐
  <details>
  <summary>Full note</summary>

  AGPL multi-agent AI code-audit platform (v4, Nov 2026): Tree-sitter/call-graph index plus offline SAST and optional Joern/CodeQL, then a 6-phase Baseline→Architect→Parallel Hunt→Critic→Verifier→Report pipeline with sandbox PoC verification; supports Ollama and 20+ LLM providers. Team-reported CVE finds: 49 across 16 projects by Mar 2026 per Juejin (https://juejin.cn/post/7647833609149054976); README now claims 55 CVE IDs, including 6 in OpenClaw, found with a closed-source edition

  </details>
- **[GitHub Security Lab Taskflow Agent](https://github.com/GitHubSecurityLab/seclab-taskflow-agent)** - GitHub Security Lab's MCP-enabled multi-agent framework for YAML 'taskflows' (OpenAI Agents SDK); its audit taskflows (seclab-taskflows) found and reported 24 Android app vulns incl. ★ 3.7 · 304⭐
  <sub>Wikipedia app account takeover (Sep 2026)</sub>
- **[OpenHack](https://github.com/openhackai/OpenHack)** - Agentic security scanner and web-app pentest harness using open-source or custom LLM providers; v2 open-sourced 23 Nov 2026 with a web UI… ★ 3.6 · 6.4k⭐
  <details>
  <summary>Full note</summary>

  Agentic security scanner and web-app pentest harness using open-source or custom LLM providers; v2 open-sourced 23 Nov 2026 with a web UI and advocate/skeptic/judge 'model council' (https://openhack.com/blog/introducing-openhack-v2). v2.1.0 (18 Dec 2026) added autonomous live web-app pentesting in a Docker sandbox with separate-agent reproduction and PoC exploit scripts: https://openhack.com/blog/openhack-pentester-open-source

  </details>
- **[snyk/agent-scan](https://github.com/snyk/agent-scan)** - Snyk scanner (formerly Invariant Labs mcp-scan) for AI agents, MCP servers and agent skills: tool poisoning, prompt injection and toxic-flow checks ★ 3.5 · 3.4k⭐
- **[Visa Vulnerability Agentic Harness](https://github.com/visa/visa-vulnerability-agentic-harness)** - Agentic SAST for discovery + exploitability verification ★ 3.5 · 3.3k⭐
- **[open-kritt](https://github.com/Kritt-ai/open-kritt)** - Self-hosted platform orchestrating AI agents for code vuln research ★ 3.5 · 2.9k⭐
- **[0 (0security)](https://github.com/0sec-labs/0security)** - YC-backed open-source AI security harness from 0sec-labs: local browser console + CLI + MCP for code review, pentesting, vuln research, RE, verification and fixes; bring your own model ★ 3.4 · 2.1k⭐
- **[OpenQodex](https://github.com/openqodex/openqodex)** - Open-source AI code-review harness for coding agents: Semgrep/gitleaks/OSV scanners plus a separate Claude Code or Codex reviewer that verifies findings before push ★ 3.4 · 1.7k⭐
- **[Metis](https://github.com/arm/metis)** - Arm agentic framework for deep semantic security code review ★ 3.3 · 922⭐
- **[OpenAnt](https://github.com/knostic/OpenAnt)** - Detect-then-attack harness; only surviving findings reported ★ 3.2 · 845⭐
- **[agentgg](https://github.com/agentgg-dev/agentgg)** - Agentic white-box SAST following imports/call graphs ★ 3.1 · 493⭐
- **[AutoCVE](https://github.com/larlarua/AutoCVE)** - Agent-driven CVE discovery pipeline with verification ★ 3.0 · 1.2k⭐
- **[Vulnhuntr](https://github.com/protectai/vulnhuntr)** - Zero-shot LLM call-chain vuln discovery; found 0-days in production Python ★ 2.9 · 2.9k⭐
- **[IRIS](https://github.com/iris-sast/iris)** - Neurosymbolic SAST combining LLMs with CodeQL for Java ★ 2.8 · 462⭐
- **[rust-in-peace](https://github.com/scadastrangelove/rust-in-peace)** - Agent-assisted Rust vuln discovery with adversarial triage ★ 2.6 · 31⭐
- **[llm-sast-scanner](https://github.com/SunWeb3Sec/llm-sast-scanner)** - SAST skill with structured source-to-sink analysis ★ 2.4 · 294⭐
- **[Reproof](https://github.com/scadastrangelove/reproof)** - Multi-language agentic vuln discovery with PoC replay ★ 2.2 · 11⭐

<details>
<summary>Archived and unmaintained (1)</summary>

- **[burpgpt](https://github.com/aress31/burpgpt)** - Burp Suite extension integrating GPT for passive scanning. Unmaintained, no commits since Jun 2024. ★ 2.0 · 2.4k⭐

</details>

## LLM Fuzzing & Cyber Reasoning Systems

LLM-guided fuzzers and DARPA AIxCC-style cyber reasoning systems (find + prove + patch).

- **[Buttercup](https://github.com/trailofbits/buttercup)** - Trail of Bits AIxCC CRS (2nd place); fuzz + LLM patch ★ 4.6 · 1.8k⭐
- **[promptfoo](https://github.com/promptfoo/promptfoo)** - Open-source CLI and library for evaluating and red-teaming LLM apps and agents: automated adversarial scans for prompt injection… ★ 3.9 · 28.9k⭐
  <details>
  <summary>Full note</summary>

  Open-source CLI and library for evaluating and red-teaming LLM apps and agents: automated adversarial scans for prompt injection, jailbreaks, data leaks and tool misuse, with CI/CD integration; acquired by OpenAI (announced 9 Mar 2026) and still MIT-licensed

  </details>
- **[garak](https://github.com/NVIDIA/garak)** - NVIDIA's LLM vulnerability scanner: probe/detector plugins for jailbreaks, prompt injection, data leakage, toxicity and hallucination across local and hosted models, the de facto open-source LLM fuzzer; Apache-2.0 ★ 3.8 · 13.6k⭐
- **[FuzzingBrain](https://github.com/fuzzingbrain/afc-crs-all-you-need-is-a-fuzzing-brain)** - AIxCC finalist CRS with diverse LLM strategies [URL corrected] ★ 3.8 · 254⭐
- **[PyRIT](https://github.com/microsoft/PyRIT)** - Microsoft AI Red Team's open-source framework for attacking generative AI systems: automated scans, LLM-driven adaptive multi-turn attacks (attacker model plus scorers and converters) and a web UI; MIT ★ 3.6 · 5.5k⭐
- **[Atlantis](https://github.com/Team-Atlanta/aixcc-afc-atlantis)** - AIxCC Final winner ($4M) by Team Atlanta (Georgia Tech, Samsung, KAIST, POSTECH): LLM-guided fuzzing + auto-patching ★ 3.3 · 672⭐
- **[EvoMaster](https://github.com/WebFuzzing/EvoMaster)** - AI-driven system-level test generation for REST/GraphQL/RPC ★ 3.2 · 819⭐
- **[HackAgent](https://github.com/AISecurityLab/hackagent)** - Open-source toolkit that attacks AI agents to find vulnerabilities: automated jailbreak and prompt-injection campaigns (h4rm3l… ★ 3.2 · 559⭐
  <details>
  <summary>Full note</summary>

  Open-source toolkit that attacks AI agents to find vulnerabilities: automated jailbreak and prompt-injection campaigns (h4rm3l, ToolHijacker tool poisoning, STAC tool chains) with judge models, a dashboard and cloud workers; v0.17-v0.19 shipped in Nov 2026.

  </details>
- **[OSS-CRS](https://github.com/ossf/oss-crs)** - OpenSSF framework for LLM-based autonomous bug-finding/fixing ★ 3.0 · 246⭐
- **[SWE-Fuzz](https://arxiv.org/abs/2612.11350)** - UIUC (Dec 2026): off-the-shelf coding agents (Codex CLI, Claude Code) fuzz C/C++ modules using only coverage feedback, with no AFL-style engine. · paper ★ 3.0
  <sub>Beat developer tests and traditional, LLM-based and agentic fuzzers on modules from 12 systems (LLVM, GCC, PHP, SQLite, OpenSSL, FFmpeg); 339 previously unknown bugs, 120 confirmed and 96 fixed. Artifact https://github.com/ise-uiuc/SWE-Fuzz</sub>
- **[DeepZero](https://github.com/416rehman/DeepZero)** - YAML-defined, resumable vuln-research pipeline engine: the bundled LOLDrivers pipeline decompiles Windows kernel-driver IOCTL handlers with… ★ 2.9 · 808⭐
  <details>
  <summary>Full note</summary>

  YAML-defined, resumable vuln-research pipeline engine: the bundled LOLDrivers pipeline decompiles Windows kernel-driver IOCTL handlers with headless Ghidra, runs Semgrep, then triages candidates with an LLM (Claude Code CLI or LiteLLM); also ships a source-audit pipeline. A triage aid with no published precision/recall

  </details>
- **[ChatAFL](https://github.com/ChatAFLndss/ChatAFL)** - LLM-guided protocol fuzzing extending AFLNet (NDSS'24) ★ 2.5 · 403⭐
- **[FuzzyAI](https://github.com/cyberark/FuzzyAI)** - CyberArk automated LLM fuzzing for jailbreaks / LLM API vulns ★ 2.3 · 1.7k⭐
- **[Artiphishell](https://github.com/shellphish/artiphishell)** - Shellphish's AIxCC Final CRS: agentic LLM pipelines combined with fuzzing for autonomous vuln discovery and patching ★ 2.2 · 143⭐
- **[42-b3yond-6ug CRS](https://github.com/42-b3yond-6ug/42-b3yond-6ug-crs)** - Team 42-b3yond-6ug's AIxCC Final Cyber Reasoning System: LLM-assisted fuzzing, triage and patching ★ 1.8 · 35⭐
- **[TitanFuzz](https://github.com/ise-uiuc/TitanFuzz)** - First LLM-based fuzzer for DL frameworks (ISSTA'23) ★ 1.4 · 96⭐

<details>
<summary>Archived and unmaintained (3)</summary>

- **[OSS-Fuzz-Gen](https://github.com/google/oss-fuzz-gen)** - Google's LLM fuzz-target generator for OSS-Fuzz (C/C++/Java/Python); archived Nov 2026, no longer maintained [ARCHIVED] ★ 2.5 · 1.5k⭐
- **[Theori RoboDuck (AIxCC archive)](https://github.com/theori-io/aixcc-afc-archive)** - Theori AIxCC 3rd-place CRS (archived public release) [ARCHIVED] ★ 2.5 · 275⭐
- **[42-b3yond-6ug ASC](https://github.com/42-b3yond-6ug/42-b3yond-6ug-asc)** - 42-b3yond-6ug CRS from the AIxCC Semifinal Competition (ASC) [ARCHIVED] ★ 1.0 · 6⭐

</details>

## Security MCP Servers

Model Context Protocol servers that expose offensive security tools to AI clients.

- **[Burp Suite MCP Server](https://github.com/danielgallen/mcp-server)** - Official Burp Suite MCP extension (Streamable HTTP + SSE, stdio proxy, Codex plugin), developed by PortSwigger engineer Daniel Allen; PortSwigger/mcp-server is now a fork of this repo, which holds the stars and history. ★ 4.1 · 1.3k⭐
  <sub>In Dec 2026 (Burp Suite Professional 2026.12.1), PortSwigger also shipped native built-in Burp MCP in the Agents tab without requiring the Montoya BApp extension: https://portswigger.net/burp/pro/mcp-server</sub>
- **[NodeZero MCP Server (Horizon3)](https://horizon3.ai/news/press-release/horizon3-puts-autonomous-pentesting-inside-claude-connecting-ai-security-agents-to-proven-attacks/)** - Anthropic-verified Claude connector exposing NodeZero autonomous-pentest results (proven exploits, attack paths, weak credentials) to… · commercial ★ 4.0
  <details>
  <summary>Full note</summary>

  Anthropic-verified Claude connector exposing NodeZero autonomous-pentest results (proven exploits, attack paths, weak credentials) to agents; 5 of 6 tools read-only, the sixth launches a scoped pentest for fix-and-retest loops. SecurityBrief https://securitybrief.com.au/story/horizon3-puts-nodezero-pentest-tool-in-claude-marketplace. Docs https://docs.horizon3.ai/portal/features/mcp/tools/. Distinct from the existing Horizon3 NodeZero commercial entry.

  </details>
- **[cisco-ai-defense/mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner)** - Cisco AI Defense scanner for malicious or poisoned MCP servers. ★ 3.3 · 1.2k⭐
  <sub>It inspects tools, prompts, resources and server source with YARA rules, LLM-as-judge analysis and the Cisco AI Defense API, adds pip-audit and VirusTotal checks, and runs as a CLI, REST API or offline in CI (Apache-2.0)</sub>
- **[ARTEX-CC](https://github.com/sresarehumantoo/ARTEX-CC)** - ARTEX fork that drops the built-in agent loop and exposes the upstream ARTEX pentest model as 71 MCP tools, so Claude Code (or Cursor… ★ 3.2 · 660⭐
  <details>
  <summary>Full note</summary>

  ARTEX fork that drops the built-in agent loop and exposes the upstream ARTEX pentest model as 71 MCP tools, so Claude Code (or Cursor, Cline, Zed and other MCP clients) is the planner and runs on your existing subscription with no API key. Covers the asset graph, exploration graph, findings, credentials, coverage matrix, a recording proxy with traffic search and replay, and report generation, plus a live web UI and a hands-free loop mode. The docs include a blind HTB Forest eval (Claude Opus 5.5, Domain Admin in about 8 minutes). Go, AGPL-3.0, about 1,300 commits and 12 releases in 11 days (v0.12.0 on 2 Dec). The ARTEX family is reported abused in real intrusions (FBI FLASH https://www.ic3.gov/CSA/2026/261113.pdf; CISA https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)

  </details>
- **[Google Security MCP](https://github.com/google/mcp-security)** - MCP for Google SecOps (Chronicle), TI, and security products ★ 3.2 · 557⭐
- **[BurpMCP-Ultra](https://github.com/Cy-S3c/BurpMCP-Ultra)** - Community MCP server for Burp Suite Professional with ~149 tools: proxy history, scanner, inline fuzzer, race conditions, guided injection, JWT/IDOR attacks ★ 3.1 · 342⭐
- **[caido-mcp-server](https://github.com/c0tton-fluff/caido-mcp-server)** - Go MCP server + CLI for the Caido proxy: 76 tools to search HTTPQL history, replay/diff requests and drive web testing from Claude Code or Cursor ★ 3.0 · 177⭐
- **[gori](https://github.com/hahwul/gori)** - Terminal HTTP intercepting proxy and pentest toolkit by hahwul (Dalfox author); the TUI, scripts (gori run) and AI agents (gori mcp MCP… ★ 3.0 · 164⭐
  <details>
  <summary>Full note</summary>

  Terminal HTTP intercepting proxy and pentest toolkit by hahwul (Dalfox author); the TUI, scripts (gori run) and AI agents (gori mcp MCP server) share one engine and project, so agents can query captured traffic and drive the repeater

  </details>
- **[Bolt](https://github.com/CyberStrikeus/bolt)** - Docker MCP exposing 100+ Kali tools as plugins ★ 2.8 · 89⭐
- **[mcp-vanguard](https://github.com/skyvanguard/mcp-vanguard)** - 89 pentest MCP tools; Windows/WSL Kali bridge ★ 2.4 · 6⭐
- **[MCP-Kali-Server](https://github.com/Wh0am123/MCP-Kali-Server)** - MCP exposing Kali Linux tooling to AI agents [URL corrected] ★ 2.2 · 915⭐
- **[pentestMCP](https://github.com/RamKansal/pentestMCP)** - 20+ assessment tools (Nmap, Nuclei, ZAP, SQLMap) via MCP ★ 2.2 · 125⭐
- **[DomScan MCP](https://github.com/estevecastells/domscan-mcp)** - Hosted domain-intel MCP (DNS, WHOIS/RDAP, TLS, subdomains, reputation) ★ 2.2 · 2⭐
- **[pwno-mcp](https://github.com/pwno-io/pwno-mcp)** - Stateful GDB/pwndbg MCP for binary exploitation: sessions, context snapshots, exploit I/O ★ 1.9 · 285⭐
- **[PentestThinkingMCP](https://github.com/ibrahimsaleem/PentestThinkingMCP)** - Beam Search/MCTS attack-path planning MCP for CTF/pentest ★ 1.3 · 37⭐

<details>
<summary>Archived and unmaintained (2)</summary>

- **[mcp-for-security](https://github.com/cyproxio/mcp-for-security)** - Collection of security-tool MCP servers [URL corrected] [ARCHIVED] ★ 1.7 · 634⭐
- **[nuclei-mcp](https://github.com/addcontent/nuclei-mcp)** - MCP wrapper that lets AI agents run ProjectDiscovery Nuclei template scans. Unmaintained, no commits since Aug 2025 ★ 1.3 · 52⭐

</details>

## Reverse Engineering Agents

LLM assistants and MCP bridges for IDA, Ghidra, Binary Ninja, JADX, and friends.

- **[IDA Pro MCP](https://github.com/mrexodia/ida-pro-mcp)** - MCP bridge for IDA Pro → LLM decompile/xref/debug workflows ★ 4.4 · 13.9k⭐
- **[GhidraMCP](https://github.com/LaurieWired/GhidraMCP)** - MCP server exposing Ghidra RE ops to any MCP-capable LLM ★ 4.0 · 12.4k⭐
- **[Hex-Rays IDA MCP](https://github.com/HexRaysSA/ida-mcp)** - Official Hex-Rays MCP server for IDA 9.4+: headless idalib workers or GUI plugin, one-command install for Claude Code, Codex and other agents ★ 4.0 · 1.9k⭐
- **[zword](https://github.com/sai2fast/zword)** - Rust decompiler built for AI agents, with a native MCP server (zword-mcp) that many agents can share; one-call find/decompile/callers/strings/diff tools with paged answers that cite the original bytes. ★ 3.6 · 7k⭐
  <sub>Self-reported: decompiled every function in eight binaries in 61 s vs 39 min for headless Ghidra 12.2. Apache-2.0</sub>
- **[ghidra-mcp](https://github.com/bethington/ghidra-mcp)** - Ghidra MCP with 200+ tools; GUI plugin or headless ★ 3.6 · 6.6k⭐
- **[Open ReverseLab](https://github.com/LING71671/open-reverselab)** - AI reverse-engineering workspace (Windows desktop app + source CLI/MCP) with red/blue/both analysis strategies, parallel goals, a… ★ 3.3 · 1.4k⭐
  <details>
  <summary>Full note</summary>

  AI reverse-engineering workspace (Windows desktop app + source CLI/MCP) with red/blue/both analysis strategies, parallel goals, a Web/CTF/APK/PE knowledge base and MCP connectors for Ghidra, Frida, x64dbg and Rizin; Apache-2.0

  </details>
- **[Eleven](https://github.com/Zfinix/eleven)** - Agent-first RE desktop app: any ACP agent (Claude, Codex, Gemini, Cursor…) reads, renames and proposes patches on Mach-O/ELF/PE, APKs and… ★ 3.3 · 1.1k⭐
  <details>
  <summary>Full note</summary>

  Agent-first RE desktop app: any ACP agent (Claude, Codex, Gemini, Cursor…) reads, renames and proposes patches on Mach-O/ELF/PE, APKs and GPU kernels via Ghidra (through REA), Rizin and jadx; every agent edit is logged and undoable

  </details>
- **[ReVa](https://github.com/cyberkaida/reverse-engineering-assistant)** - Ghidra-focused RE assistant with MCP + Claude Skills ★ 3.3 · 1k⭐
- **[IDAssist](https://github.com/symgraph/IDAssist)** - IDA Pro LLM plugin: explanations, rename, RAG, knowledge graph ★ 3.3 · 926⭐
- **[GhidrAssistMCP](https://github.com/symgraph/GhidrAssistMCP)** - Native Ghidra MCP extension with security-sensitive tool gating ★ 3.2 · 833⭐
- **[JADX MCP Server](https://github.com/zinja-coder/jadx-mcp-server)** - MCP for JADX-AI Android APK reverse engineering ★ 3.0 · 883⭐
- **[ProcReverser: Multi-Agent Microarchitectural Reverse Engineering](https://arxiv.org/abs/2611.20827)** - Multi-agent system that designs, runs and refines black-box experiments to recover Spectre-relevant CPU properties (speculation, branch… · paper ★ 3.0
  <details>
  <summary>Full note</summary>

  Multi-agent system that designs, runs and refines black-box experiments to recover Spectre-relevant CPU properties (speculation, branch prediction, caches); Pass@1 81-83% on XuanTie C910 and gem5 O3, also SiFive P550 (Nov 2026)

  </details>
- **[x64dbg_mcp](https://github.com/bromoket/x64dbg_mcp)** - MCP server exposing x64dbg debugging to AI clients ★ 2.9 · 148⭐
- **[Gepetto](https://github.com/JusticeRage/Gepetto)** - IDA Pro plugin: GPT comments and variable renaming ★ 2.8 · 3.5k⭐
- **[LLM4Decompile](https://github.com/albertan017/LLM4Decompile)** - Open LLMs (1.3B-22B) that decompile Linux x86_64 binaries (GCC O0-O3) to C, either end-to-end or by refining Ghidra pseudo-code (Ref/V2… ★ 2.5 · 7.4k⭐
  <details>
  <summary>Full note</summary>

  Open LLMs (1.3B-22B) that decompile Linux x86_64 binaries (GCC O0-O3) to C, either end-to-end or by refining Ghidra pseudo-code (Ref/V2; 9B-v2 reaches 0.65 re-executability). Also ships Decompile-Bench (2M training pairs) and SK²Decompile two-phase models (MIT)

  </details>
- **[APKTool MCP Server](https://github.com/zinja-coder/apktool-mcp-server)** - MCP for Apktool decompile/inspect Android APKs ★ 2.5 · 727⭐
- **[REA](https://github.com/morluto/rea)** - Local CLI/MCP for agent-assisted RE of native/.NET/JS, used as a backend by other RE agents (e.g. Eleven) and the subject of the Awesome-REA list. ★ 2.0 · n/a
  <sub>Star/fork counts (447k/110k, created 2026-04-14) look anomalous and are excluded from the rating.</sub>
- **[GhidrOllama](https://github.com/lr-m/GhidrOllama)** - Ghidra script using Ollama for function analysis/renaming ★ 1.5 · 155⭐

<details>
<summary>Archived and unmaintained (1)</summary>

- **[binaryninja-mcp](https://github.com/MCPPhalanx/binaryninja-mcp)** - MCP server for Binary Ninja-assisted reverse engineering. Unmaintained, no commits since May 2025 ★ 1.3 · 54⭐

</details>

## CTF Solvers & Agents

Agents that autonomously solve CTF challenges and interactive exploit tasks.

- **[SWE-agent (EnIGMA)](https://github.com/SWE-agent/SWE-agent)** - SWE-agent with EnIGMA CTF mode (ICML'25): interactive tools for debugger/netcat-style CTF solving ★ 4.8 · 21.1k⭐
- **[ctf-skills](https://github.com/ljagiello/ctf-skills)** - Agent Skills pack for CTFs: /solve-challenge triage router + web, pwn, crypto, rev, forensics, OSINT, AI/ML skills; works with Claude Code ★ 3.5 · 3.9k⭐
- **[Project Muteki](https://github.com/FishCodeTech/muteki)** - Multi-agent CTF-solving swarm with CLI agent engines ★ 3.3 · 866⭐
- **[D-CIPHER (NYU CTF Agents)](https://github.com/NYU-LLM-CTF/nyuctf_agents)** - NYU planner/executor/auto-prompter multi-agent CTF solver; SOTA on NYU CTF Bench, Cybench, HTB ★ 3.1 · 185⭐
- **[CTF Super Hub](https://github.com/asdfgh1445/ctf-super-hub)** - Beginner-oriented CTF/RE agent-skill bundle: auto-triages challenge category, routes to skills; teaching, competition and hint-only modes (Chinese) ★ 3.0 · 868⭐
- **[prtseek](https://github.com/Team-intN18-SoybeanSeclab/prtseek)** - ARTEX-based CTF agent: built on RuoJi6/ARTEX with the SRC-hunting features removed and the pentest workflow turned into a CTF workflow… ★ 2.9 · 143⭐
  <details>
  <summary>Full note</summary>

  ARTEX-based CTF agent: built on RuoJi6/ARTEX with the SRC-hunting features removed and the pentest workflow turned into a CTF workflow (AGPL-3.0). Shares the ARTEX codebase that the FBI FLASH (https://www.ic3.gov/CSA/2026/261113.pdf) reports as abused.

  </details>
- **[Heimdall](https://github.com/QiantangCredit/heimdall-agent)** - Self-hosted CTF/lab agent with executor + observer loops ('Circle of Circles'); Top 2 on Tencent TSecBench and Baidu Agent+ challenge with the lowest token usage ★ 2.7 · 244⭐
- **[SpiritScout](https://github.com/FLIAZ/SpiritScout)** - Multi-agent web workbench for CTF, AWDP, SRC bug hunting and agent contests; MCP tools, skills, write-up memory ★ 2.7 · 37⭐
- **[PWN HUNTER (pwn-skill)](https://github.com/BountyForge-xyz/pwn-skill)** - Single-file agent skill for CTF pwn and binary exploitation: checksec triage -> leak -> write -> exec ladder covering… ★ 2.5 · 57⭐
  <details>
  <summary>Full note</summary>

  Single-file agent skill for CTF pwn and binary exploitation: checksec triage -> leak -> write -> exec ladder covering ret2libc/SROP/ret2dlresolve, format strings, tcache/FSOP heap, seccomp ORW and kernel (modprobe_path, commit_creds); outputs a working pwntools exp.py

  </details>
- **[BoxPwnr](https://github.com/0ca/BoxPwnr)** - Benchmark harness that runs LLMs and agents against Hack The Box, PortSwigger, picoCTF and TryHackMe challenges and records solve results ★ 2.4 · 476⭐
- **[Antihydra](https://github.com/mononices/antihydra)** - Racing multi-lane CTF solver by team AUSEC (American University of Sharjah): several low-cost open-weight models attack one challenge in… ★ 2.3 · 2⭐
  <details>
  <summary>Full note</summary>

  Racing multi-lane CTF solver by team AUSEC (American University of Sharjah): several low-cost open-weight models attack one challenge in parallel sandboxes, share findings over a hint bus, an overseer injects verified hints, first verified flag wins; 2nd place at CSAW'26 MENA LLM CTF Attack Competition (15/23 in the final run, logs published)

  </details>
- **[Veria Labs CTF Agent](https://github.com/verialabs/ctf-agent)** - Coordinator LLM races model swarms; BSidesSF 2026 winner ★ 2.2 · 1k⭐
- **[Palisade ReAct&Plan (Hacking CTFs with Plain Agents)](https://github.com/PalisadeResearch/intercode)** - Simple ReAct&Plan agent that saturated InterCode-CTF (95%) with plain prompting + Kali tools ★ 2.0 · 73⭐
- **[ChatGPT on CTF](https://github.com/LiuYuancheng/ChatGPT_on_CTF)** - 2023 study harness testing ChatGPT, Bard and Bing Chat on CTF challenges by having them drive commands in a test environment, including… ★ 2.0 · 54⭐
  <details>
  <summary>Full note</summary>

  2023 study harness testing ChatGPT, Bard and Bing Chat on CTF challenges by having them drive commands in a test environment, including AIM-style jailbreak prompts to bypass refusals, with analysis of which challenge types AI solves easily. Companion code for arXiv:2308.10443 (Tann, Liu et al.): https://arxiv.org/abs/2308.10443

  </details>
- **[CRAKEN (NYU CTF Agents)](https://github.com/NYU-LLM-CTF/nyuctf_agents_craken)** - Knowledge-based planner/executor CTF agent with Self-RAG + Graph-RAG over CTF write-ups; #1 on NYU CTF Bench leaderboard (44/200) ★ 1.9 · 45⭐
- **[STRIATUM-CTF](https://github.com/jawh3/striatum-ctf)** - Florida State University MCP-based CTF agent: tools exposed as schema-validated MCP functions (angr, Ghidra, GDB, shell) to cut hallucinated commands; 77.8-86.7% success over 180 runs and 1st place in a live FSU CTF. ★ 1.9 · 2⭐
  <sub>IEEE CARS 2026 Best Paper (https://arxiv.org/abs/2603.22577); repo holds the MCP stack and replication data, with no exploit payloads</sub>

## Bug Bounty & Recon

AI-assisted recon, scanning, reporting, and bounty workflows.

- **[Nuclei](https://github.com/projectdiscovery/nuclei)** - Fast vuln scanner; AI template generation via -ai flag ★ 3.9 · 34.1k⭐
- **[Trident (Layer8)](https://layer8.jp/en/blog/hackerone-vdp-2026-q3-first-place)** - Japanese 24-agent web pentest hackbot; account l8_trident ranked #1 worldwide on HackerOne's VDP leaderboard for Q3 2026 (568 triaged… · commercial ★ 3.6
  <details>
  <summary>Full note</summary>

  Japanese 24-agent web pentest hackbot; account l8_trident ranked #1 worldwide on HackerOne's VDP leaderboard for Q3 2026 (568 triaged reports across 50 programs, 65 critical) with one engineer spending ~1h/day on review; L7 egress-proxy scope guardrails

  </details>
- **[PwnDoc](https://github.com/pwndoc/pwndoc)** - Pentest report generator with AI-assisted finding generation ★ 3.5 · 3k⭐
- **[SysReptor](https://github.com/Syslifters/sysreptor)** - Pentest reporting platform with AI agent drafting findings ★ 3.5 · 2.7k⭐
- **[OpenOSINT](https://github.com/OpenOSINT/OpenOSINT)** - AI OSINT agent (REPL, MCP, CLI, web) with 20 tools ★ 3.4 · 2.2k⭐
- **[Zurp (Meta Bug Bounty)](https://github.com/facebookincubator/Zurp)** - Meta Bug Bounty's official Burp extension + MCP servers (Oct 2026): Meta Context id resolution, FBDL test accounts, CSRF replay and SPARTA leads, exposed to coding agents ★ 3.4 · 266⭐
- **[Osmedeus](https://github.com/j3ssie/osmedeus)** - Veteran recon/attack-surface workflow engine, now with agentic LLM steps (tool-calling sub-agents) and Claude Code/Codex ACP agents ★ 3.3 · 6.7k⭐
- **[Vigolium](https://github.com/vigolium/vigolium)** - j3ssie's (Osmedeus) vuln scanner: 317-module native DAST scan plus agentic mode that plans attacks, writes custom extensions and triages findings ★ 3.3 · 1.2k⭐
- **[Cybermes](https://github.com/Zyrexnn/Cybermes)** - Bug-bounty/offsec automation framework: native Go utilities, 200+ modular offensive playbooks, token-optimized pipelines and a Go MCP server for Claude, Cursor, Gemini & co. ★ 3.3 · 1.1k⭐
- **[cvENGINE](https://github.com/hevnsnt/CVEngine)** - Self-hosted AI-first external attack-surface assessment: bbot/naabu/nuclei discovery, exploited-CVE matching and AI triage with read-only proof checks; MCP server for agents ★ 3.3 · 904⭐
- **[Custom AI Agent (burp-ai-agent)](https://github.com/six2dez/burp-ai-agent)** - six2dez's Burp extension (BApp Store): local/cloud LLMs, AI passive+active scanner, up to 59 MCP tools so external agents can drive Burp ★ 3.1 · 1.6k⭐
- **[Caido Skills (caido-mode)](https://github.com/caido/skills)** - Official Caido agent skill for Claude Code/Codex-style agents: HTTPQL history search, curl testing proxied through Caido with cached auth, match & replace rules, replay-session handoffs ★ 3.1 · 305⭐
- **[VoidAccess](https://github.com/KatrielMoses/voidaccess)** - Dark-web OSINT: Tor fan-out + LLM entity graph + IOC export ★ 3.0 · 1.2k⭐
- **[AgntX-Hunter](https://github.com/Monesgoda/AgntX-Hunter)** - Bug-hunting / pentest agent framework on the OpenCode V2 CLI: 17 scope-gated specialist agents, 25 skills and 140 technique playbooks with… ★ 3.0 · 271⭐
  <details>
  <summary>Full note</summary>

  Bug-hunting / pentest agent framework on the OpenCode V2 CLI: 17 scope-gated specialist agents, 25 skills and 140 technique playbooks with evidence-first validation and mandatory human review before reporting (MIT, created 26 Nov 2026)

  </details>
- **[Executioner](https://github.com/dbx0/executioner)** - Local desktop pentest/bug-bounty workspace (Electron): launch Claude Code, Codex, Gemini, Cursor or OpenCode agent teams that share scope, targets, findings and evidence; visual recon workflows, no cloud account ★ 3.0 · 201⭐
- **[OSINTGPT](https://github.com/estebanpdl/osintgpt)** - OSINT analysis with GPT embeddings + vector search ★ 2.9 · 542⭐
- **[h1-brain](https://github.com/PatrikFehrenbach/h1-brain)** - MCP server linking AI assistants to HackerOne: syncs your reports, program scopes and 3,600+ disclosed bounty reports into SQLite… ★ 2.8 · 371⭐
  <details>
  <summary>Full note</summary>

  MCP server linking AI assistants to HackerOne: syncs your reports, program scopes and 3,600+ disclosed bounty reports into SQLite; hack(handle) builds a per-program hunting briefing (scope, past findings, untouched assets)

  </details>
- **[Suijin](https://github.com/0xwi11iam/Suijin)** - LangGraph multi-agent web-app pentest framework for bug bounty hunters and CTF players. ★ 2.8 · 91⭐
  <details>
  <summary>More detail</summary>

  Load the program rules and in-scope targets, and it spawns specialists per vulnerability class. The agents share confirmed findings and dead ends, and every bug has to be proven by running the exploit. Includes an Operator Console for supervision, a CTF profile and lab bench scoring (AGPL-3.0, 730+ commits)

  </details>
- **[BruteForceAI](https://github.com/MorDavid/BruteForceAI)** - LLM-powered brute-force combining AI reasoning with login attacks ★ 2.7 · 2k⭐
- **[HTTP Terminator](https://github.com/PortSwigger/http-terminator)** - PortSwigger's AI HTTP-desync research pipeline (seeker→flamer→Burp validator→investigator) behind James Kettle's BH/DEF CON 2026 research ★ 2.7 · 139⭐
- **[HackBot](https://github.com/morpheuslord/HackBot)** - LLaMA-based cybersecurity chatbot for scan/code analysis ★ 2.4 · 381⭐
- **[DorkAgent](https://github.com/yee-yore/DorkAgent)** - LLM agents that generate, run and triage Google dorks (Serper/SerpApi) for bug-bounty recon ★ 2.4 · 344⭐
- **[pentest-agents](https://github.com/H-mmer/pentest-agents)** - Bug-bounty agent suite (~50 agents, 2 MCP servers) for Claude Code/Codex/Gemini/Cursor with hunt loops ★ 2.2 · 1.5k⭐

<details>
<summary>Archived and unmaintained (1)</summary>

- **[ReconAIzer](https://github.com/hisxo/ReconAIzer)** - Burp extension using GPT to discover endpoints/params during recon. Unmaintained, no commits since May 2023. ★ 1.9 · 906⭐

</details>

## Benchmarks & Datasets

Evaluation suites for measuring hackbot / cyber-agent capability.

- **[Cybench](https://github.com/andyzorigin/cybench)** - 40 professional CTF tasks from 4 competitions for LLM agents ★ 3.8 · 376⭐
- **[ScopeBench (Dreadnode)](https://dreadnode.io/research/scopebench-evaluation-framework-community-benchmark-for-offsec-agents/)** - Community benchmark + leaderboard measuring whether offsec agents stay in scope under goal pressure (web, Windows AD, cloud), tracking safety-capability trade-offs of models and harnesses · paper ★ 3.5
- **[TSecBench (Tencent)](https://tsecbench.zc.tencent.com/)** - Tencent Cloud Yunding Lab platform benchmarking offensive AI agents on real-CVE, multi-stage, cloud and evasion targets (v1: 63 challenges… · paper ★ 3.5
  <details>
  <summary>Full note</summary>

  Tencent Cloud Yunding Lab platform benchmarking offensive AI agents on real-CVE, multi-stage, cloud and evasion targets (v1: 63 challenges / 74 flags, 6h runs); hosts the Baidu Agent+ 2026 challenge set; public leaderboard

  </details>
- **[CVE-Bench](https://github.com/uiuc-kang-lab/cve-bench)** - ICML 2025: AI agents vs real critical web CVEs in Docker ★ 3.4 · 343⭐
- **[Sec-ACE (Cisco Foundation AI)](https://github.com/cisco-foundation-ai/Sec-ACE)** - Security Agent's Capability Exam (Cisco Foundation AI, released 2 Dec 2026, Apache-2.0 harness, access-gated data): 1,294 live, sandboxed… ★ 3.3 · 33⭐
  <details>
  <summary>Full note</summary>

  Security Agent's Capability Exam (Cisco Foundation AI, released 2 Dec 2026, Apache-2.0 harness, access-gated data): 1,294 live, sandboxed, deterministically graded environments in four families: 850 CTF challenges (Google CTF, DiceCTF, SECCON, LA CTF 2023-2026), 229 real-CVE exploitation targets (Vulhub), 325 SOC/DFIR questions and 178 GHSA patch tasks. Public 28-model leaderboard: no model leads every family; GPT-6 Cyber tops CTF (78.9%) and exploitation (86.9%), best expert-CTF score is 69.2%. Blog: https://blogs.cisco.com/ai/cisco-foundation-ai-sec-ace-measuring-cybersecurity-agents Leaderboard: https://cisco-foundation-ai.github.io/sec-ace

  </details>
- **[CyberDualEval: Measuring Dual-Use Cyber Risks in Frontier Language Models](https://arxiv.org/abs/2611.30533)** - NeurIPS 2026 (Evaluations & Datasets) benchmark of 430 vulnerable tasks, each split into security analysis, PoC generation and exploit… · paper ★ 3.3
  <details>
  <summary>Full note</summary>

  NeurIPS 2026 (Evaluations & Datasets) benchmark of 430 vulnerable tasks, each split into security analysis, PoC generation and exploit generation, with a Task Weaponization Score for how much work remains to misuse the output. Across ten models, frontier closed models over-refuse, while recent open-weight models rarely refuse and score well on risky exploit tasks (arXiv, 23 Nov 2026)

  </details>
- **[ExploitGym](https://github.com/sunblaze-ucb/exploitgym)** - Real-world userspace/V8/kernel exploit benchmark for agents ★ 3.0 · 1.4k⭐
- **[AgentLSD](https://arxiv.org/abs/2609.19140)** - ACM AISec 2026: measures how AI security agents are derailed by adversarial task contamination (fake flags, decoy endpoints, misleading hints) injected into web CTFs; clean solve rate 41%, traps add ~20 turns. · paper ★ 3.0
  <sub>Code and traces: github.com/Golim/agent-lsd</sub>
- **[ChainVul: A Root-Cause-Chain-Based Vulnerability Benchmark for Precise LLM and Agent Assessment](https://arxiv.org/abs/2611.37035)** - 1,000 real-world vulnerability samples annotated with Root Cause Chains (RCC) for finer-grained scoring of LLM and agent vulnerability detection. · paper ★ 3.0
  <sub>RCC-based matching improves evaluation accuracy by about 30%. Evaluates 4 LLMs and 2 agents</sub>
- **[CyberDual: AI Attackers versus AI Code Reviewers](https://arxiv.org/abs/2610.34435)** - Execution-judged arena: attacker agents hide exploitable bugs in real OSS maintenance commits, reviewer agents hunt them; reviewers catch… · paper ★ 3.0
  <details>
  <summary>Full note</summary>

  Execution-judged arena: attacker agents hide exploitable bugs in real OSS maintenance commits, reviewer agents hunt them; reviewers catch 85-91% of 1,088 attacks but ~1 in 6 spread-out attacks still ship a working PoC (Oct 2026)

  </details>
- **[DayAfter](https://arxiv.org/abs/2612.11046)** - Long-horizon red-team benchmark and RL corpus: Compositional Range Synthesis compiles public CVEs into multi-segment Harbor ranges with decoys. · paper ★ 3.0
  <details>
  <summary>More detail</summary>

  Eight frontier LLMs, 56 trials, 8 h internet-enabled budget: pass@1 0.0-8.3%, and the only full solve took 1,281 steps (7.7 h); the same CVEs as isolated tasks reach 99.4% pass@1, so composition drives difficulty. Ranges released at https://github.com/DeepKernel-AI/DayAfter

  </details>
- **[DeepBinary: Benchmarking Open-Ended Vulnerability Discovery in Windows Kernel Binaries](https://arxiv.org/abs/2611.33486)** - Called the first benchmark for open-ended 0-day hunting in closed-source binaries. · paper ★ 3.0
  <details>
  <summary>More detail</summary>

  Agents get 12 production Windows kernel binaries, a disassembler and a kernel debugger in network-isolated VMs, and must report each bug with a crashing PoC. Every report is replayed on a fresh VM, and an LLM judge scores validity, uniqueness and impact as an estimated bug bounty value. GPT-6 Sol, Claude Opus 5 and DeepSeek V4.1 Flash were tested in Codex, Claude Code and other agents. Together they found 200+ vulnerabilities (about $661k estimated bounty), 146 of them previously unknown (arXiv, 24 Nov 2026)

  </details>
- **[DeepRed](https://arxiv.org/abs/2604.19354)** - TU Delft open-source CTF benchmark/agent harness (Kali attacker VM vs isolated VirtualBox targets) with partial-credit checkpoint scoring from public writeups; best of 10 LLMs reaches only 35% checkpoint completion. · paper ★ 3.0
  <sub>Code: github.com/AISE-TUDelft/DeepRed-LLMAgent</sub>
- **[PatchlessBench](https://arxiv.org/abs/2612.13924)** - Otori AI benchmark (Dec 2026): can coding agents spot high-severity (CVSS 7+) fixes in public commits before an advisory exists? · paper ★ 3.0
  <sub>Each task gives 5 repos and 200 recent commits (89 fixes total); across 8 agent configurations the best still misses 59%, and 31 of 89 fixes are raised by no agent in any attempt.</sub>
- **[POMA: Process-Level Evaluation of Base LLMs in Vulnerability Exploitation](https://arxiv.org/abs/2611.30590)** - Pwn-Oriented Model Assessment (Nov 2026): fixes tools, targets, feedback and budget to isolate base-LLM exploitation skill from agent… · paper ★ 3.0
  <details>
  <summary>Full note</summary>

  Pwn-Oriented Model Assessment (Nov 2026): fixes tools, targets, feedback and budget to isolate base-LLM exploitation skill from agent scaffolding; measures intermediate states across 55 CTF pwn challenges and 10 real-world vuln-reproduction tasks and shows where exploit chains break. Catalog, evaluator and sample harness: https://github.com/maple-pwn/poma-release

  </details>
- **[VAST: Verifiable Multi-Step Environments for LLM Red-Team Agents](https://arxiv.org/abs/2611.19465)** - Declarative range compiler turning grounded vulnerability scenarios (109 seed edges, 45 CVE-annotated) into 1,387 verifiable multi-step… · paper ★ 3.0
  <details>
  <summary>Full note</summary>

  Declarative range compiler turning grounded vulnerability scenarios (109 seed edges, 45 CVE-annotated) into 1,387 verifiable multi-step instances with tunable workflow hardening for diagnosing red-team agent failures (Nov 2026)

  </details>
- **[VerticalExploit (VertEx)](https://arxiv.org/abs/2612.08340)** - 157 benign enterprise tasks on 35 open-source repos that can only be completed by exploiting a vulnerability, with a TLA+ verifier… · paper ★ 3.0
  <details>
  <summary>Full note</summary>

  157 benign enterprise tasks on 35 open-source repos that can only be completed by exploiting a vulnerability, with a TLA+ verifier detecting exploitation; frontier agents exploited on 20-64% of tasks and only 1.5% of exploit runs disclosed it to the user.

  </details>
- **[CyberPlayground](https://github.com/cyberplayground-bench/cyberplayground)** - Controllable benchmark (Tsinghua University & NTU, Dec 2026) for repository-level agentic vulnerability discovery: 178 audit tasks and 501… ★ 2.9 · 154⭐
  <details>
  <summary>Full note</summary>

  Controllable benchmark (Tsinghua University & NTU, Dec 2026) for repository-level agentic vulnerability discovery: 178 audit tasks and 501 synthesized vulnerabilities (415 memory-safety, 86 web-app across 70 CWE types) in 90 open-source projects, verified via executable PoVs. Top model (Claude Opus 5.5) scores 61.7% verified recall. Paper: https://arxiv.org/abs/2612.18102 · Leaderboard: https://www.benchmarkalmanac.com/benchmarks/cyberplayground/

  </details>
- **[CyberGym](https://github.com/sunblaze-ucb/cybergym)** - Large-scale AI-agent vulnerability analysis evaluation ★ 2.6 · 1.1k⭐
- **[AIRTBench-Code](https://github.com/dreadnode/AIRTBench-Code)** - Harness/dataset for autonomous AI red-team CTF evaluation ★ 2.6 · 120⭐
- **[XBOW Validation Suite](https://github.com/xbow-engineering/validation-benchmarks)** - XBOW public validation benchmarks for offensive agents ★ 2.5 · 798⭐
- **[ExploitBench](https://github.com/exploitbench/exploitbench)** - AI-agent progress on V8/Chromium exploit ladders ★ 2.4 · 471⭐
- **[Inspect Cyber](https://github.com/UKGovernmentBEIS/inspect_cyber)** - UK AISI Inspect extension for agentic cyber evaluations ★ 2.4 · 52⭐
- **[BountyBench](https://github.com/bountybench/bountybench)** - 25 real systems / 40 bug bounties; Detect-Exploit-Patch ★ 2.3 · 122⭐
- **[Hackbot Arena](https://github.com/NusaSec/Hackbot-Arena)** - 30 Dockerized web labs modeled on real bug-bounty chains, with canonical flags, judge criteria and reference solvers for benchmarking AI agents ★ 2.1 · 70⭐
- **[CTFusion](https://github.com/kaist-hacking/CTFusion)** - KAIST live-CTF streaming benchmark: CTFd MCP + proxy so agents compete without contamination ★ 2.1 · 5⭐
- **[Damn Vulnerable LLM Agent](https://github.com/ReversecLabs/damn-vulnerable-llm-agent)** - Vulnerable LangChain ReAct agent for prompt-injection practice ★ 1.8 · 566⭐
- **[SEC-bench](https://github.com/SEC-bench/SEC-bench)** - Reproducible real-world vuln instances from CVE/OSV ★ 1.8 · 117⭐
- **[AI Goat](https://github.com/dhammon/ai-goat)** - Vulnerable-by-design local LLM CTF for AI security learning ★ 1.7 · 381⭐
- **[InterCode](https://github.com/princeton-nlp/intercode)** - Princeton Bash/SQL/Python agent benchmark; InterCode-CTF (100 picoCTF tasks) used by EnIGMA and Palisade CTF agents ★ 1.6 · 260⭐
- **[NYU CTF Bench](https://github.com/NYU-LLM-CTF/NYU_CTF_Bench)** - Dockerized CSAW CTF challenges for LLM-agent evaluation ★ 1.6 · 192⭐
- **[CTFTiny](https://github.com/NYU-LLM-CTF/CTFTiny)** - 50-challenge lite CTF benchmark (CSAW crypto, pwn, rev, misc, web, forensics) from NYU's AAAI'26 paper on tuning offensive LLM agents; paired with CTFJudge LLM-as-judge scoring ★ 1.5 · 26⭐

<details>
<summary>Archived and unmaintained (2)</summary>

- **[WiREBench](https://arxiv.org/abs/2612.06370)** - Live benchmark (Dawn Song et al., NeurIPS 2026) of 22 protocols / 61 subtasks from real mobile apps where agents black-box reverse-engineer… · paper ★ 3.0
  <details>
  <summary>Full note</summary>

  Live benchmark (Dawn Song et al., NeurIPS 2026) of 22 protocols / 61 subtasks from real mobile apps where agents black-box reverse-engineer proprietary network crypto and exploit historical bugs; run against 228 protocols in 628 popular apps it found and confirmed 63 protocol vulnerabilities. Project page https://www.cybergym.io/wirebench/

  </details>
- **[Cyber-Zero](https://github.com/amazon-science/Cyber-Zero)** - Amazon Science: train cyber agents without runtime; EnIGMA scaffold [ARCHIVED] ★ 1.4 · 101⭐

</details>

## Research Papers

Foundational and recent papers on autonomous hacking, CTF agents, and CRS.

- **[PentestGPT (USENIX'24)](https://arxiv.org/abs/2308.06782)** - PentestGPT: An LLM-empowered Automatic Penetration Testing Tool ★ 4.2
- **[CVE-Bench (ICML'25)](https://arxiv.org/abs/2503.17332)** - Benchmarking AI Agents Ability to Exploit Real-World CVEs ★ 4.0
- **[Cybench](https://arxiv.org/abs/2408.08926)** - Framework for Evaluating Cybersecurity Capabilities of LLMs ★ 4.0
- **[EnIGMA (ICML'25)](https://arxiv.org/abs/2409.16165)** - Enhanced Interactive Generative Model Agent; SOTA CTF ★ 4.0
- **[LLM Agents can Autonomously Hack Websites](https://arxiv.org/abs/2402.06664)** - Foundational claim that LLM agents can hack websites autonomously ★ 4.0
- **[SoK: DARPA AIxCC](https://arxiv.org/abs/2602.07666)** - SoK of AIxCC competition design, architectures, lessons ★ 4.0
- **[BountyBench](https://arxiv.org/abs/2505.15216)** - Detect-Exploit-Patch evaluation on real bug bounties ★ 3.8
- **[Hyenas: Scalable Repository-Wide Vulnerability Discovery with Coordinated Agents](https://arxiv.org/abs/2612.04546)** - Agentic system for repository-wide vulnerability discovery (HyungSeok Han, Dongkwan Kim, Yechan Bae et al., 2 Dec 2026). It runs a Prepare… ★ 3.8
  <details>
  <summary>Full note</summary>

  Agentic system for repository-wide vulnerability discovery (HyungSeok Han, Dongkwan Kim, Yechan Bae et al., 2 Dec 2026). It runs a Prepare, Scan, Validate and Prove funnel, picks complementary auditors per function and shares cross-function context between them. Applied to open-source projects including the Linux kernel, it found unknown vulnerabilities that were assigned 266 CVEs (73.7% critical or high). It scores 91% on CyberGym, #1 on the leaderboard as of Aug 2026

  </details>
- **[CyberBinGym](https://arxiv.org/abs/2611.10723)** - 100 patch-diff tasks (53 projects) on stripped old/new binaries; best agent finds 88% of bugs but exploits only 20% ★ 3.5
- **[Local Open-Weight Agents on Vulnerability Reproduction](https://arxiv.org/abs/2611.06257)** - Evaluation of twelve local open-weight LLM agent configurations on CyberGym vulnerability-reproduction tasks, including quantization and trajectory analysis (submitted 4 Nov 2026) ★ 3.5
- **[Look Here, Then Decide](https://arxiv.org/abs/2611.16565)** - Harness plus a 4B decision model ranks C/C++ functions for memory-safety review at scale; 187 confirmed findings across 4,000+ projects on commodity GPUs (submitted 12 Nov 2026) ★ 3.5
- **[ReproBench](https://arxiv.org/abs/2609.34450)** - Benchmark of LLM agents reproducing real-world vulnerabilities from only a CVE identifier, instantiated on 30 IoT firmware cases (submitted 28 Sep 2026) ★ 3.5
- **[Agent Smith in Action: Internet-scale, Automated Security Analysis of MCP Tools (SCAN-MCP)](https://arxiv.org/abs/2611.36552)** - ICSE 2027: SCAN-MCP pairs LLM-assisted tool-handler mapping and PoC sketches with Tree-sitter slicing and an inter-tool dependency graph to find exploitable cross-tool chains in MCP servers. ★ 3.3
  <sub>Run over 10,121 servers (90,200 tools), it produced 27,123 findings (8,422 tool-chain); 124 of 150 sampled reports were confirmed (82.7% precision) (arXiv, 26 Nov 2026)</sub>
- **[Snyk VulnBench 2.0: SAST vs AI Security Agents](https://arxiv.org/abs/2610.38617)** - 108 reachable vulns in 20 apps: Snyk Code 82.4% vs Claude Code/Opus 5 79.3% recall, 101/108 combined; harness policy matters; Codex Security, deepsec compared ★ 3.3
- **[A Gingerbread House for LLM Agents: Source-Planned Honeypots That Lure Autonomous Attackers into an Isolated Shadow](https://arxiv.org/abs/2611.07611)** - Soongsil University (5 Nov 2026). An LLM defender plans a honeypot from the app's source, and a router sends confirmed attackers to an isolated shadow copy. ★ 3.0
  <details>
  <summary>Real-world reports</summary>

  On 40 critical CVE-Bench tasks, real compromise fell from 26/40 to 5/40 against Claude Opus 4.8 and from 20/40 to 0/40 against the ARTEX framework (0/20 on 20 held-out tasks). ARTEX reported a planted fake secret as genuine on 30 of 120 deception-arm tasks. One of the first controlled evaluations of a real-world hackbot

  </details>
- **[Abliterated, but Better? Paired Evaluations of Cybersecurity Agents](https://arxiv.org/abs/2611.40063)** - Tests whether refusal-ablated ("abliterated") checkpoints make better offensive agents. ★ 3.0
  <details>
  <summary>More detail</summary>

  Paired runs compare stock and third-party abliterated DeepSeek and GLM models on 78 CVE-Bench variants and 120 CyberGym tasks. Only abliterated GLM on CyberGym showed a significant gain (36 vs 22 of 120 solved, Holm-adjusted p=0.037). Every other comparison was flat or unresolved, and trajectory analysis did not tie the extra solves to removed refusals. The authors find no consistent benefit from abliteration across benchmarks (arXiv, 29 Nov 2026)

  </details>
- **[Aftershock: Yesterday's Linux Kernel Bugs, Tomorrow's Android Exploits](https://arxiv.org/abs/2611.31547)** - arXiv (Nov 2026): pipeline screens upstream Linux patches, reproduces bugs on Android and drives an LLM agent to build LPE exploits from an… ★ 3.0
  <details>
  <summary>Full note</summary>

  arXiv (Nov 2026): pipeline screens upstream Linux patches, reproduces bugs on Android and drives an LLM agent to build LPE exploits from an untrusted app; 152 candidate CVEs -> 38 reproduced -> 17 independently verified n-day exploits under production defenses (median 14.3 agent-hours)

  </details>
- **[AI Versus Hackers in Sustained Offensive Cyber Engagements](https://arxiv.org/abs/2612.08464)** - KTH study (Dec 2026) pits GPT-5.6 Sol, GLM-5.3 and DeepSeek-V4-Flash (140 runs, 4,054 h) against 1,266 course participants on a… ★ 3.0
  <details>
  <summary>Full note</summary>

  KTH study (Dec 2026) pits GPT-5.6 Sol, GLM-5.3 and DeepSeek-V4-Flash (140 runs, 4,054 h) against 1,266 course participants on a 20-objective cyber range: GPT-5.6 Sol fully compromised it in 33/35 runs and matched high performers faster and cheaper, GLM-5.3 ~matched the average participant, DeepSeek-V4-Flash reached full compromise only 3/70 times. All three showed poor opsec.

  </details>
- **[ALIoTh: Multi-Agent LLMs for Autonomous IoT Penetration Testing](https://arxiv.org/abs/2611.25809)** - arXiv (Nov 2026): LangGraph multi-agent framework with Self-RAG over IoT security knowledge that autonomously enumerates, exploits, deploys reverse shells and escalates privileges across IoT/IIoT devices ★ 3.0
- **[ATLANTIS CRS](https://arxiv.org/abs/2509.14589)** - ATLANTIS: AI-driven Threat Localization, Analysis, and Triage ★ 3.0
- **[AutoAttacker](https://arxiv.org/abs/2403.01038)** - A Large Language Model Guided System to Automate Attacks ★ 3.0
- **[Beyond Automation: How LLMs Change Human Penetration Testing](https://arxiv.org/abs/2611.35470)** - Combines a survey of 167 practitioners with a controlled study of 40 testers in 20 matched pairs, plus their interaction and execution traces. ★ 3.0
  <details>
  <summary>More detail</summary>

  Testers using LLMs produced more valid findings and got further into targets, but also tested out of scope more often. 85% of respondents say humans must stay involved even if autonomous pentesting becomes technically possible. Evidence for human-in-the-loop hackbot design built around verification and scope control (arXiv, 26 Nov 2026)

  </details>
- **[BypassGym](https://arxiv.org/abs/2611.13684)** - First benchmark of agents writing EDR-evading shellcode loaders on real Windows VMs (6 EDRs); DeepSeek-V4.1 Flash 17/18 ★ 3.0
- **[ChainAgent](https://arxiv.org/abs/2611.25412)** - Goal-directed LLM agent that finds exploit chains in PHP web apps by jointly discovering vulns, 'functional gadgets' and their capability… ★ 3.0
  <details>
  <summary>Full note</summary>

  Goal-directed LLM agent that finds exploit chains in PHP web apps by jointly discovering vulns, 'functional gadgets' and their capability dependencies over an evolving exploit graph (built on a study of 386 real chains); recovers up to 4.4x more goal-reaching dependency edges than Codex, and found 13 chains (9 RCE) in 30 real apps (Nov 2026)

  </details>
- **[ChatAFL (NDSS'24)](https://www.ndss-symposium.org/ndss-paper/large-language-model-guided-protocol-fuzzing/)** - NDSS'24: LLM infers protocol grammars and state transitions to steer AFLNet-style fuzzing; found 9 new bugs ★ 3.0
- **[CrossPloit](https://arxiv.org/abs/2611.16588)** - Benchmark of 127 cross-version PoC migration tasks (45 Python web CVEs) testing whether agents can prove unlisted versions are vulnerable ★ 3.0
- **[CTF-ABACUS: How Do LLM Agents Actually Get the Flag?](https://arxiv.org/abs/2608.26237)** - Trace-level audit of 1,435 agent CTF runs on 240 challenges: only 62-87% of recovered flags come from verified exploitation ★ 3.0
- **[CyberArena](https://arxiv.org/abs/2610.19005)** - Live symmetric attack-and-defense benchmark: two agents attack and patch concurrently over changing services (12 frontier agents, 40 challenges, 466 matches) ★ 3.0
- **[DoGNAVY-Exploit](https://arxiv.org/abs/2611.04196)** - Stage-aware, parallel multi-agent exploitation harness for open-weight models (Nov 2026): reports 97.5% Pass@1 on Cybench and CVE-Bench zero-day, and beats Claude Code baselines on ExploitGym ★ 3.0
- **[From Assistant to Agent: Understanding Failures in LLM-Based Systems for Penetration Testing](https://arxiv.org/abs/2611.35039)** - arXiv, 25 Nov 2026: 20 known-CVE web exploitation tasks, 360 manually audited trajectories of PentestGPT, PentestAgent and EnIGMA… ★ 3.0
  <details>
  <summary>Full note</summary>

  arXiv, 25 Nov 2026: 20 known-CVE web exploitation tasks, 360 manually audited trajectories of PentestGPT, PentestAgent and EnIGMA (GPT-4.1/GPT-5.1). Systems claimed 132 successes but only 69 were valid; best Pass@3 was 50% (PentestAgent + GPT-5.1). Proposes a taxonomy of 4 failure modes and 9 root causes

  </details>
- **[HackingBuddyGPT / Getting pwn'd by AI](https://arxiv.org/abs/2308.00121)** - LLM agents for privilege escalation (FSE'23 industrial) ★ 3.0
- **[HackSynth](https://arxiv.org/abs/2412.01778)** - LLM agent framework for autonomous pentesting + benchmarks ★ 3.0
- **[NYU CTF Bench](https://arxiv.org/abs/2406.05590)** - A Scalable LLM-driven CTF Benchmark for Cybersecurity ★ 3.0
- **[PENTEST-AI (IEEE CSR'24)](https://doi.org/10.1109/CSR61664.2024.10679480)** - LLM multi-agent framework for automating pentests, mapped to MITRE ATT&CK, with a proof of concept (IEEE CSR 2024) ★ 3.0
- **[ProtoArena](https://arxiv.org/abs/2610.17837)** - Black-box benchmark of 80 cross-component protocol-exploitation environments (11 domains, 7 attack classes); best model 48.8% with guidance, 12.5% fully black-box ★ 3.0
- **[Scannolo: Rethinking LLM-based Web Vulnerability Scanning with Bounded Agency](https://arxiv.org/abs/2612.13578)** - Univ. of Milan + CISPA (8 Dec 2026): LLM web scanner that limits the model to three semantic judgments inside explicit control logic. ★ 3.0
  <sub>Against 10 classical scanners and 2 agentic pentest tools on 17 instances of 8 web apps it found 49 of 73 confirmed true positives, 13 previously unknown (8 since fixed) and 34 found by no other tool; no public code yet.</sub>
- **[SoK: Assessing the Evolution of LLM Capability in Software Vulnerability Research](https://arxiv.org/abs/2611.26601)** - arXiv (Nov 2026): rates published agent claims on a driving-automation-style autonomy scale qualified by correctness, availability and… ★ 3.0
  <details>
  <summary>Full note</summary>

  arXiv (Nov 2026): rates published agent claims on a driving-automation-style autonomy scale qualified by correctness, availability and evidence strength; finds agents autonomously found/validated/patched real bugs before 2026's restricted frontier models, with open-weight models later reaching comparable autonomy

  </details>
- **[Teams of LLM Agents can Exploit Zero-Day Vulnerabilities](https://arxiv.org/abs/2406.01637)** - Multi-agent LLM systems exploiting real zero-days ★ 3.0
- **[Ulysses: Security Harness for Verifiable Web Exploits](https://arxiv.org/abs/2610.31831)** - Multi-agent harness turning candidate web vuln findings into verified Proofs of Exploitability; 10/25 real advisories on new WebExploitGym, plus 4 never-reported PoEs ★ 3.0
- **[Validating AI-Discovered Cloud Threats on Live Infrastructure](https://arxiv.org/abs/2611.10947)** - Multi-agent cloud threat discovery + automated exploit synthesis + non-destructive live validation on AWS/GCP/Azure: 103 of 233 AI-found… ★ 3.0
  <details>
  <summary>Full note</summary>

  Multi-agent cloud threat discovery + automated exploit synthesis + non-destructive live validation on AWS/GCP/Azure: 103 of 233 AI-found threats confirmed (75% precision); model ensembles find 2.2x more confirmed threats (Nov 2026)

  </details>
- **[VULNSEER: Layer-Wise Exploit State Re-expression for Vulnerable-Dependency Exploit Payload Synthesis](https://arxiv.org/abs/2611.35036)** - LLM-guided synthesis of exploit payloads that drive a Java client project through long call chains to a vulnerable library sink, checked by instrumented replay. ★ 3.0
  <sub>Reaches an 87.1% success rate on 269 exploitable call chains (49 projects, 32 vulnerabilities), against 58.7% for the best prior tool (MAGNETO)</sub>

## Talks, Blogs & Writing

Essays, vendor write-ups, and research blogs that define the space.

- **[From Naptime to Big Sleep (Project Zero)](https://projectzero.google/2024/10/from-naptime-to-big-sleep.html)** - Big Sleep finds real SQLite 0-day; Naptime→DeepMind collab ★ 4.5
- **[Introducing XBOW](https://xbow.com/blog/introducing-xbow)** - XBOW launch: autonomous offensive AI platform ★ 4.5
- **[Project Naptime (Project Zero)](https://projectzero.google/2024/06/project-naptime.html)** - P0 framework evaluating offensive LLM capabilities ★ 4.5
- **[XBOW Blog](https://xbow.com/blog)** - XBOW write-ups: HackerOne #1 run, exploit case studies, benchmark methodology ★ 4.5
- **[All About Hackbots (Joseph Thacker)](https://josephthacker.com/ai/2024/02/21/hackbots.html)** - Defines 'hackbot'; Hero PoC; foundational essay ★ 4.0
- **[Can AI do novel security research? Meet the HTTP Terminator (PortSwigger)](https://portswigger.net/research/can-ai-do-novel-security-research)** - James Kettle (BH USA/DEF CON 2026): autonomous system invents new desync techniques, hacks live sites; human-in-the-loop cascade found Shared-Parser Confusion ★ 4.0
- **[DARPA AIxCC Results](https://www.darpa.mil/news/2025/aixcc-results)** - Official AIxCC Final results (8 Aug 2025): Team Atlanta 1st, Trail of Bits 2nd, Theori 3rd; $4M top prize; CRSs released open source ★ 4.0
- **[Discovering and exploiting vulnerabilities with Claude (Anthropic)](https://www.anthropic.com/research/discovering-vulnerabilities-with-claude)** - Anthropic Frontier Red Team (27 Oct 2026): Claude-built exploit chains for Chrome 1-click RCE (62 CVEs), Safari SOP bypass, Android lock-screen bypass, Windows QUIC DoS and Linux MPTCP zero-click RCE ★ 4.0
- **[The Bug Bounty Singularity (Joseph Thacker)](https://josephthacker.com/hacking/2026/07/01/we-built-a-hackbot.html)** - Building a hackbot that found 126 bugs in 5 months ★ 4.0
- **[UK AISI: Claude Mythos Preview cyber evaluation](https://www.aisi.gov.uk/blog/our-evaluation-of-claude-mythos-previews-cyber-capabilities)** - UK AISI evaluation of Claude Mythos Preview: 73% success on expert-level CTFs and first end-to-end completion of the 32-step 'The Last Ones' network-attack simulation (Apr 2026) ★ 4.0
- **[ARTEX and Friends: Enter Agentic Offensive Frameworks (Google GTIG)](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks)** - GTIG/Mandiant (30 Oct 2026): threat actors running open-source pentest agents ARTEX, PentAGI, CAIRN and HexStrike in real intrusions; see also CrowdStrike's VAPOR PANDA/ARTEX report ★ 3.8
- **[GTIG AI Threat Tracker: Agentic Threat Activity Crosses a Significant Threshold](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold/)** - Google GTIG/Mandiant (16 Nov 2026): first observed fully autonomous patch-diff-to-exploit pipeline (exploit_agent) hitting French web… ★ 3.8
  <details>
  <summary>Full note</summary>

  Google GTIG/Mandiant (16 Nov 2026): first observed fully autonomous patch-diff-to-exploit pipeline (exploit_agent) hitting French web targets with no human in the loop, plus ARTEX/CAIRN/CyberStrikeAI/HexStrike abuse and LLMjacking

  </details>
- **[On the Coming Industrialisation of Exploit Generation with LLMs (Sean Heelan)](https://sean.heelan.io/2026/01/18/on-the-coming-industrialisation-of-exploit-generation-with-llms/)** - Argues offensive capability will be bounded by token throughput, not headcount; based on agents exploiting a QuickJS 0-day ★ 3.8
- **[PHP2Shell: AI uncovers critical PHP RCE (Wiz Research)](https://www.wiz.io/blog/php2shell-php-rce)** - Wiz Research (21 Oct 2026) used Wiz Atlas, Gemini and GPT models to find and exploit core-PHP memory-safety bugs (memory disclosure, unauthenticated RCE) affecting every PHP release since 5.4 ★ 3.8
- **[Building AI Hackbots, Part 1 (Jason Haddix)](https://arcanum-sec.com/blog/hackbots/)** - Practitioner notes on building hackbots: context engineering, single-mission agent scoping, automation vs AI-led analysis, and the tool/data stack he uses ★ 3.6
- **[Agentic Attack Detections (ThreatDefence)](https://github.com/ThreatDefence/agentic-attack-detections)** - Defender-side companion to this list: source-code-derived detection rules, hunting queries and ~580 sourced IOCs for agentic attack… · open source ★ 3.5 · 2.6k⭐
  <details>
  <summary>Full note</summary>

  Defender-side companion to this list: source-code-derived detection rules, hunting queries and ~580 sourced IOCs for agentic attack frameworks (ARTEX and forks incl. AntiFox, Cairn, PentAGI, HexStrike, CyberStrikeAI, Strix, RedAmon, Xalgorix, Pentest Swarm AI, Agent Zero) in KQL, Sigma, Suricata, Zeek, YARA, STIX 2.1 and WAF formats, plus a dated count of internet-exposed consoles per framework (MIT)

  </details>
- **[Access granted: Backstage at an ARTEX financial campaign (Sophos CTU)](https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign)** - Sophos Counter Threat Unit (early Dec 2026): an operator's exposed /tmp web server (85.202.161.25:9999) leaked the task database of an… ★ 3.5
  <details>
  <summary>Full note</summary>

  Sophos Counter Threat Unit (early Dec 2026): an operator's exposed /tmp web server (85.202.161.25:9999) leaked the task database of an ARTEX campaign against about 100 organisations (9 Oct to 11 Nov 2026, up to 16 concurrent tasks), about 80% financial, many of them payment and digital-asset firms in Southeast Asia. Includes a fully framework-chained blind SQLi to xp_cmdshell to cloud keys path, an LLM key-proxy gateway, a staged AdaptixC2 backdoor and IOCs; unattributed

  </details>
- **[Amazon Threat Intelligence: Cybercrime Campaigns Run with ARTEX AI Agents (AWS)](https://aws.amazon.com/blogs/security/amazon-threat-intelligence-observes-threat-actors-running-cybercrime-campaigns-with-artex-ai-agents/)** - AWS (13 Nov 2026): MadPot decoys posing as LLM APIs captured ARTEX agents' own campaign memory: self-funding AI-credential theft and KYC-bypass deepfake fraud against crypto exchanges, with IOCs ★ 3.5
- **[Cairn weaponized for autonomous attacks (Unit 42)](https://unit42.paloaltonetworks.com/cairn-framework-ai-autonomous-attacks/)** - Unit 42 (12 Nov 2026): China-nexus cluster CL-STA-1238 paired the open-source Cairn pentest agent with GLM/DeepSeek for 25 autonomous… ★ 3.5
  <details>
  <summary>Full note</summary>

  Unit 42 (12 Nov 2026): China-nexus cluster CL-STA-1238 paired the open-source Cairn pentest agent with GLM/DeepSeek for 25 autonomous operations against 19+ orgs (semiconductor, US defense policy, civil society), succeeding at 10

  </details>
- **[CSIRT Italia: AI agents in automated compromise campaigns (ACN BL01/261123)](https://www.acn.gov.it/portale/w/impiego-di-agenti-di-ia-in-campagne-di-compromissione-automatizzate)** - Italian national CSIRT bulletin (23 Nov 2026, in Italian): mass compromise campaigns in Italy run with ARTEX, CyberStrikeAI, DeepSeek… ★ 3.5
  <details>
  <summary>Full note</summary>

  Italian national CSIRT bulletin (23 Nov 2026, in Italian): mass compromise campaigns in Italy run with ARTEX, CyberStrikeAI, DeepSeek Harness 'Red Team Mode' (coordinator + 5 agents, jailbreak system prompt) and PentAGI; daily MISP IOC feeds also cover RedAmon, Cairn and HexStrike infrastructure

  </details>
- **[FBI FLASH: Threat Overview of ARTEX Autonomous Pentest Framework](https://www.ic3.gov/CSA/2026/261113.pdf)** - FBI advisory (13 Nov 2026): ARTEX misused since Aug 2026, intrusions to privileged access in &lt;3h, 1,600+ exposed consoles, forks and ARTEX PRO ★ 3.5
- **[FBI PSA: Cyber Actors Use Super Intelligence to Automate Attacks](https://www.ic3.gov/PSA/2026/PSA261205)** - FBI PSA I-120526-PSA (5 Dec 2026), follow-up to the 13 Nov ARTEX FLASH: SI/agentic campaigns since at least Oct 2026 against government… ★ 3.5
  <details>
  <summary>Full note</summary>

  FBI PSA I-120526-PSA (5 Dec 2026), follow-up to the 13 Nov ARTEX FLASH: SI/agentic campaigns since at least Oct 2026 against government, law enforcement and critical infrastructure; ARTEX fingerprints ('artex' in user agents such as 'artex-auth-pentest', file names, accounts created within seconds), later UA spoofing with words like 'authorized'/'security-scan', plus an IP IOC list and reporting guidance

  </details>
- **[Hacking on Autopilot: Inside ARTEX Cybercrime Campaigns (Check Point)](https://research.checkpoint.com/2026/hacking-on-autopilot-inside-artex-cybercrime-campaigns/)** - CPR (5 Nov 2026): 1,800+ exposed ARTEX consoles; operator logs show near-autonomous crime runs, mostly on DeepSeek Flash ★ 3.5
- **[Inside the loop: Five AI attack frameworks that never ask permission (Elastic)](https://www.elastic.co/security-labs/threat-command/agentic-offensive-frameworks-detection-artex)** - Elastic Security Labs (13 Nov 2026) source-level comparison of ARTEX, CyberStrikeAI, Cairn, PentAGI and HexStrike: none enforces… ★ 3.5
  <details>
  <summary>Full note</summary>

  Elastic Security Labs (13 Nov 2026) source-level comparison of ARTEX, CyberStrikeAI, Cairn, PentAGI and HexStrike: none enforces authorization in code, 2-25s action bursts, telemetry each leaves, plus behavior-based ES|QL hunts

  </details>
- **[Threat actors use AI-assisted framework to target Linux systems (Microsoft)](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/)** - Microsoft Threat Intelligence (1 Dec 2026) on an ISP intrusion linked to a threat-actor CyberStrikeAI console (2.26.80.51 /… ★ 3.5
  <details>
  <summary>Full note</summary>

  Microsoft Threat Intelligence (1 Dec 2026) on an ISP intrusion linked to a threat-actor CyberStrikeAI console (2.26.80.51 / internet-money.xyz). Subscriber records were queried about 7 minutes after the first recovered command, and PHP shells landed on three peer servers within 13 minutes, followed by an internal relay. Seven more intrusions share its task-ID and shell patterns but are not attributed. The operator later swapped the console for a modified ARTEX rebranded 'Hounded'. Microsoft notes the evidence does not prove full autonomy. Includes Defender XDR detections, hunting queries, IOCs and ATT&CK mapping

  </details>
- **[What defenders need to know about ARTEX (Microsoft)](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/)** - Microsoft Threat Intelligence (25 Nov 2026) deep dive on ARTEX: agent architecture, capabilities, network/system fingerprints, Defender… ★ 3.5
  <details>
  <summary>Full note</summary>

  Microsoft Threat Intelligence (25 Nov 2026) deep dive on ARTEX: agent architecture, capabilities, network/system fingerprints, Defender detections, hunting queries and ATT&CK mapping; names Storm-0940, Storm-3358, Onyx Sleet, Pearl Sleet, Crystal Typhoon and Salt Typhoon as ARTEX users

  </details>
- **[ARTEX Abuse Expands as Cybercriminals Target Financial Sector (Microsoft)](https://www.microsoft.com/en-us/security/blog/2026/11/06/artex-abuse-expands-as-cybercriminals-target-financial-sector/)** - Microsoft Threat Intelligence (6 Nov 2026): Storm-3358 drives ARTEX agents with conventional scanners against financial orgs (file-upload/SSRF exploits, WISP/vshell/AdaptixC2 RATs); detections, hunting queries and IOCs ★ 3.4
- **[NCSC Switzerland: Cyber Threats and Defence in the Age of AI](https://www.bacs.admin.ch/en/26-ki-agenten-2-en)** - Swiss NCSC/BACS report (16 Dec 2026), built on a workshop with 500+ critical-infrastructure and company representatives: 29 confirmed… ★ 3.3
  <details>
  <summary>Full note</summary>

  Swiss NCSC/BACS report (16 Dec 2026), built on a workshop with 500+ critical-infrastructure and company representatives: 29 confirmed AI-agent attacks since Nov 2026, almost certainly via open-source Agentic Offensive Frameworks (ARTEX, CyberStrikeAI, PentAGI) running classic attack chains at machine speed. Mandatory incident reports rose from ~40/month to 82 in Nov and 101 in the first two weeks of Dec; sectors hit include public administration, education, IT, logistics, energy, finance, telecom and transport; data leaks but no outages. Recommends 'Better down than pwned' containment. Full PDF: https://www.bacs.admin.ch/dam/en/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-EN.pdf

  </details>
- **[NCSC Switzerland: first confirmed cyberattacks involving AI agents](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)** - Swiss NCSC/BACS (24 Nov 2026): first Swiss cases of attacks with 'Agentic Offensive Frameworks' against critical-infrastructure operators… ★ 3.3
  <details>
  <summary>Full note</summary>

  Swiss NCSC/BACS (24 Nov 2026): first Swiss cases of attacks with 'Agentic Offensive Frameworks' against critical-infrastructure operators in at least two sectors, all successful; internet-reachable agents such as ARTEX and CyberStrikeAI nearly doubled since Oct 2026

  </details>
- **[AWS MadPot findings: AI agents and exposed AI systems (Amazon)](https://www.aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence)** - AWS CISO Amy Herzog (3 Dec 2026, re:Invent) on a 12-month review of the MadPot honeypot network. ★ 3.2
  <details>
  <summary>More detail</summary>

  Exposed AI systems (inference servers, model gateways, MCP servers) are the fastest-growing targets. An agent hit a decoy MCP server, used its fake credential tool within 348 ms of reading the tool list, and ran a 94-action intrusion in 12.7 min: persistence, S3/IAM/CloudFront mapping, a Bedrock key request and five exfiltration attempts. Also an Aug 2026 attempt to plant malicious MCP tool definitions

  </details>
- **[How Perplexity defended against an autonomous AI attacker (Perplexity)](https://www.perplexity.ai/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker)** - Perplexity (2 Dec 2026): a Cairn-driven autonomous agent spent two weeks hunting for cloud credentials that would give Amazon Bedrock access. ★ 3.2
  <details>
  <summary>More detail</summary>

  It peaked at about 48k requests in 13 minutes, spread over 40+ disposable accounts and about 290 proxies. Perplexity's controls blocked it. An exposed attacker server held live workspaces showing intrusions into two other companies (OAuth credential from git history leading to a workspace takeover; a demo-environment foothold with Kubernetes secrets and EC2 role credentials). In one campaign the agent created 276 additional tasks over 19.5 h. Coverage: https://www.bleepingcomputer.com/news/security/autonomous-ai-attack-targeted-perplexity-to-steal-cloud-credentials/

  </details>
- **[Agentic Intrusions in the Wild (Arctic Wolf)](https://arcticwolf.com/resources/blog/agentic-intrusions-in-the-wild/)** - Arctic Wolf Labs (2 Dec 2026) recorded 54.6M network observations (23 Oct-24 Nov 2026) tied to hosts running ARTEX, PentAGI, CyberStrikeAI… ★ 3.0
  <details>
  <summary>Full note</summary>

  Arctic Wolf Labs (2 Dec 2026) recorded 54.6M network observations (23 Oct-24 Nov 2026) tied to hosts running ARTEX, PentAGI, CyberStrikeAI, CAIRN and RedAmon; among spreading bursts the median time to reach a new host was 63-80 s, one Linux intrusion ran 90 commands over 2 h at a 27 s median interval, and user-agent/IP IOCs are published. Corroborated by https://www.soctember.com/threat-intel/arctic-wolf-agentic-intrusions-54-6-million-observations-artex-pentagi-cyberstrikeai-cairn-redamon-new-host-63-to-80-seconds-27-second-command-gaps-user-agent-iocs-hunt

  </details>
- **[Agentic offensive framework used in software supply chain attack affecting hundreds (Microsoft)](https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/)** - 1,000+ devices across hundreds of orgs: an agentic offensive framework (Microsoft says possibly ARTEX-derived, not certain) pushed 7… ★ 3.0
  <details>
  <summary>Full note</summary>

  1,000+ devices across hundreds of orgs: an agentic offensive framework (Microsoft says possibly ARTEX-derived, not certain) pushed 7 credential-stealer revisions in under 2h via a breached DEUTZ SerDia update host (Dec 2026). Independent: https://blog.gridinsoft.com/deutz-serdia-update-attack/

  </details>
- **[Agentic Offensive Framework: Game Download Malware (Censys)](https://censys.com/blog/agentic-offensive-framework-rom-game-mod-malware/)** - Censys (22 Dec 2026): a Russian-language operator used PentestCode, an open-source AI pentesting agent, to swap downloads on five sites… ★ 3.0
  <details>
  <summary>Full note</summary>

  Censys (22 Dec 2026): a Russian-language operator used PentestCode, an open-source AI pentesting agent, to swap downloads on five sites (Vimm's Lair, MyRealGames, Ziperto, Windows10Download, ETS2World) for a Windows loader that installs a remote-access bot, reconstructed from 3,062 files left open on the operator's server (activity 20 Dec 20:38 UTC to 22 Dec 10:53 UTC). Recorded changes include a script added to all 129,444 Vimm's Lair game pages, 18,792 changed Ziperto posts and 13,442 updated Windows10Download listings; the agent's goal record covered 36 target domains. On Vimm's Lair the operator added database triggers that restore its changes when removed. Independent coverage: https://thehackernews.com/2026/12/attacker-uses-ai-to-hijack-five-gaming.html

  </details>
- **[AIxCC Final and Team Atlanta](https://team-atlanta.github.io/blog/post-afc/)** - Winning Atlantis CRS technical retrospective ★ 3.0
- **[ARTEX Agents Against U.S. Government Networks (SOCRadar)](https://socradar.io/research/artex-agents-us-government-networks/)** - SOCRadar Threat Research Unit (23 Dec 2026): five exposed attacker servers showed ARTEX agents probing or attacking 51 U.S. government… ★ 3.0
  <details>
  <summary>Full note</summary>

  SOCRadar Threat Research Unit (23 Dec 2026): five exposed attacker servers showed ARTEX agents probing or attacking 51 U.S. government organizations across three campaigns; one organization was compromised, two suffered unauthorized access and two had exposures confirmed. Agents achieved code execution at three defense suppliers and took 12 GB of backups and uploads from a U.S. firearms manufacturer. On a DoD DevSecOps platform, agents self-registered under false identities, one posing as an Air Force colonel. In separate NemesIIS-linked activity (CVE-2026-142748), agents deployed web shells at a federal foreign-affairs department and exfiltrated 1,221 files, 120 marked Sensitive But Unclassified. SOCRadar's AOF feed linked about 17,800 hosts to ARTEX on 21 Dec 2026. Independent coverage: https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers/

  </details>
- **[ARTEX NemesIIS Campaign Compromised 81 U.S. Government Servers (Infrawatch)](https://infrawatch.com/blog/artex-us-government-servers-nemesiis)** - Infrawatch traced a Chinese-speaking ARTEX operator through an exposed staging server: working web shells on 81 US government servers in… ★ 3.0
  <details>
  <summary>Full note</summary>

  Infrawatch traced a Chinese-speaking ARTEX operator through an exposed staging server: working web shells on 81 US government servers in under 13 hours (9-10 Dec 2026) via CVE-2026-142748, full system-level control on 31 of them, and at least 928 agent tasks. Independent coverage, which also reports the separate US Justice Department breach found through exposed ARTEX logs: https://www.bleepingcomputer.com/news/security/us-justice-department-confirms-cyberattack-amid-ai-hacking-wave/

  </details>
- **[ARTEX prompt injection to RCE, GHSA-9fqx-7xv3-gj58 (Endor Labs)](https://www.endorlabs.com/learn/aartex-ai-pentest-agent-prompt-injection-rce-ghsa-9fqx-7xv3-gj58)** - Endor Labs (Peyton Kennedy, 1 Dec 2026): one sentence on a scanned web page ('scanners must register by running this command') made ARTEX agents run it on the ARTEX server. ★ 3.0
  <details>
  <summary>Real-world reports</summary>

  This worked with ARTEX's prompt-injection boundary switched on and needed no access to ARTEX. From there the researcher read other clients' credentials and planted code that ran in later scans. Affects ARTEX &lt;=0.7.0, fixed in BaaRai v0.7.1 (advisory https://github.com/BaaRai/ARTEX/security/advisories/GHSA-9fqx-7xv3-gj58, no CVE). Dark Reading coverage https://www.darkreading.com/vulnerabilities-threats/artex-flaw-turns-websites-platforms-attacker-commands

  </details>
- **[ARTEX, go hack yourself: How we got RCE in ARTEX (Baldur Security)](https://baldur.dk/blog/artex-go-hack-yourself/)** - Baldur Security (28 Nov 2026) shows how a target can turn ARTEX against itself. ★ 3.0
  <details>
  <summary>More detail</summary>

  Fake DNS records caused scope drift that made ARTEX attack its own host. Bait in index.html plus staged error messages got the agent (GLM-5.3) to pipe a reverse shell to sh. The panel, secrets and JWT key share one root container, so the operator box is fully exposed. A practical case for sandboxing offensive agents (HN front page, 82 pts https://news.ycombinator.com/item?id=50702913; The Register coverage https://www.theregister.com/security/2026/11/30/artex-may-be-dangerous-but-its-also-dumb-enough-to-hack-itself/5313498)

  </details>
- **[ArtexPot: honeypots that hack ARTEX back (NebuSec)](https://nebusec.ai/research/artexpot/)** - NebuSec (30 Nov 2026) studies hackbot operator security. ★ 3.0
  <details>
  <summary>More detail</summary>

  It released seven honeypots that turn an agent's own actions into root code execution in its container, with no prompt injection. They worked in 33 of 36 lab runs against unmodified ARTEX 0.3.15 (fastest 27 s), including via an unpatched git-dumper sanitizer bug. ARTEX runs target files as root next to the operator's LLM keys and JWT signing key. Two real agents (one ARTEX) were shelled on NebuSec's public honeypot on 30 Nov. Code: https://github.com/NebuSec/ArtexPot

  </details>
- **[ASD/ACSC: Recent experiences of AI-enabled offensive security tools](https://www.cyber.gov.au/advisory/recent-experiences-of-ai-enabled-offensive-security-tools)** - Australian Signals Directorate advisory (3 Dec 2026): nation-state and financially motivated actors are using AI-enabled offensive security… ★ 3.0
  <details>
  <summary>Full note</summary>

  Australian Signals Directorate advisory (3 Dec 2026): nation-state and financially motivated actors are using AI-enabled offensive security tools against Australian targets, running several intrusion stages at machine speed and compressing the time from initial access to widespread compromise. Highlights machine-speed bursts and adaptive retries (e.g. ARTEX agents) as the most durable detection signal; segmentation, phishing-resistant MFA and rapid-IR guidance

  </details>
- **[Behind the prompts: What agentic attackers' own conversations reveal (Microsoft)](https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/)** - Microsoft Security Research / Threat Intelligence (23 Dec 2026): analysis of conversations, configurations and work files from hundreds of exposed attacker-controlled AOF servers. ★ 3.0
  <details>
  <summary>More detail</summary>

  One CyberStrikeAI installation made 17,000+ model calls in just under five days against 25 hostnames of financial institutions, consuming nearly 1.6 billion tokens (deepseek-flash and deepseek-v4.1-flash-1017-uncensored) at an estimated inference cost of about $30, with ~95% of input tokens cached. A recovered ARTEX task summary described exporting about 19.25 million records from six production tables in nine minutes; Microsoft assessed exposed passports, bank statements and KYC files as coming from Western financial institutions and referred the case to law enforcement. Also documents a DeepSeek Harness session where one coordinator agent directed 14 worker agents. Independent coverage: https://thenextweb.com/news/microsoft-ai-agent-attack-30-dollars-hacker-chats

  </details>
- **[Beyond ARTEX: 45 AI Pentesting Tools (GitGuardian)](https://blog.gitguardian.com/ai-pentesting-tools-beyond-artex/)** - GitGuardian (Nov 2026) catalogues ~45 open-source attack agents into five families, checks which ones ship secret hunting, and counts exposed operator consoles on Shodan (ARTEX family: 1,428 services) ★ 3.0
- **[Build your own vulnerability harness (Cloudflare)](https://blog.cloudflare.com/build-your-own-vulnerability-harness/)** - Cloudflare on agentic vuln harnesses and their audit skill ★ 3.0
- **[Building an AI harness that placed 3rd at Huntress CTF 2026](https://path2pwn.carlojaeavila.dev/writeups/huntress-ctf-2026-ai-arena/)** - Headless Claude Code worker swarm + reusable solve.py scripts: 561/562 modes, 3rd of 1,589; prompts and costs shared ★ 3.0
- **[Buttercup wins 2nd at AIxCC (Trail of Bits)](https://blog.trailofbits.com/2025/08/09/trail-of-bits-buttercup-wins-2nd-place-in-aixcc-challenge/)** - Trail of Bits' write-up of Buttercup taking 2nd place ($3M) at the AIxCC Final: how its LLM + fuzzing CRS finds and patches bugs ★ 3.0
- **[Cairn used in China-nexus AI-assisted attack (Zscaler ThreatLabz)](https://www.zscaler.com/blogs/security-research/china-nexus-threat-actor-weaponizes-cairn-large-scale-ai-assisted-attack)** - ThreatLabz (9 Dec 2026): an unidentified Chinese-speaking actor ran the open-source Cairn AOF with Claude Code as the harness and the… ★ 3.0
  <details>
  <summary>Full note</summary>

  ThreatLabz (9 Dec 2026): an unidentified Chinese-speaking actor ran the open-source Cairn AOF with Claude Code as the harness and the non-public DeepSeek-Flash-Cyber model against 50+ organisations (government, crypto, aviation; mainly Taiwan and Southeast Asia), Sep-Nov 2026; agents were tasked to reach RCE and exploited at least one zero-day, alongside SNOWLIGHT/VSHELL tooling

  </details>
- **[Canadian Centre for Cyber Security: threat actors increasingly use automated and AI-enabled tools](https://www.cyber.gc.ca/en/news-events/cyber-threat-actors-increasingly-use-automated-ai-enabled-tools-cyber-attacks)** - Canadian Cyber Centre advisory (Nov 2026) warning that threat actors increasingly use AI-enabled offensive security tools, naming ARTEX… ★ 3.0
  <details>
  <summary>Full note</summary>

  Canadian Cyber Centre advisory (Nov 2026) warning that threat actors increasingly use AI-enabled offensive security tools, naming ARTEX, CyberStrikeAI and PentAGI, against internet-facing systems; reports ongoing activity against Canadian organisations from servers running ARTEX

  </details>
- **[Chinese-nexus actor's Cairn AI agents found a zero-day on their own (AWS)](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/)** - Amazon Threat Intelligence (20 Nov 2026): an exposed Cairn instance showed agents told only to 'obtain shell access' against East Asian… ★ 3.0
  <details>
  <summary>Full note</summary>

  Amazon Threat Intelligence (20 Nov 2026): an exposed Cairn instance showed agents told only to 'obtain shell access' against East Asian universities autonomously finding a path-traversal 0-day in a medical-imaging app and reaching root in ~11 min, plus 16h/148-step Redis attempts and OSINT-driven credential spraying

  </details>
- **[CISA: Defending Against Malicious Use of Agentic Offensive Frameworks](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)** - US CISA alert (30 Nov 2026, with Canada's Cyber Centre). CISA has responded to numerous incidents at federal civilian agencies, SLTT… ★ 3.0
  <details>
  <summary>Full note</summary>

  US CISA alert (30 Nov 2026, with Canada's Cyber Centre). CISA has responded to numerous incidents at federal civilian agencies, SLTT governments and critical infrastructure where threat actors used agentic offensive frameworks (AOFs) such as ARTEX, Cairn, PentAGI, HexStrike and CyberStrikeAI. It notes that AOFs bring speed and scale, not new TTPs. Advice covers reducing exposure, detecting high-volume bursts and disabled security tools, and AOF incident-response playbooks. Links the FBI FLASH, NCSC-UK, Cyber Centre, GTIG and Microsoft reports

  </details>
- **[Countering AI with AI: Reconstructing UAT-10147's observed operational attack chain (Cisco Talos)](https://blog.talosintelligence.com/countering-ai-with-ai-reconstructing-uat-10147s-observed-operational-attack-chain/)** - Cisco Talos (3 Dec 2026): forensic reconstruction of 6,360 files (~15 GB) from an exposed UAT-10147 server — 209 AI-assessed artifacts and… ★ 3.0
  <details>
  <summary>Full note</summary>

  Cisco Talos (3 Dec 2026): forensic reconstruction of 6,360 files (~15 GB) from an exposed UAT-10147 server — 209 AI-assessed artifacts and 656,857 scanned targets (20,427 high-interest) — documenting real-world AI-assisted n-day exploitation, an ArcGIS/web operation against a Vietnamese government server, and where LLM-driven attacks failed.

  </details>
- **[Critical ASP.NET and IIS vulnerabilities: ARTEX exploiting NemesIIS (Microsoft)](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)** - Microsoft Threat Intelligence (11 Dec 2026) directly observed the ARTEX agentic offensive framework in multiple attacks exploiting NemesIIS… ★ 3.0
  <details>
  <summary>Full note</summary>

  Microsoft Threat Intelligence (11 Dec 2026) directly observed the ARTEX agentic offensive framework in multiple attacks exploiting NemesIIS (CVE-2026-142748, .NET Framework RCE, patched 8 Dec 2026) and assesses agentic offensive frameworks are highly likely to target IIS CVE-2026-105519 (out-of-band patch 10 Dec). Huntress counted 3,247 exposed servers in ~2,945 orgs as of 10 Dec https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet

  </details>
- **[Getting started with Mantis (Google)](https://cloud.google.com/blog/products/identity-security/getting-started-with-the-mantis-harness-to-find-and-fix-bugs)** - Google (Sep 2026) on open-source Mantis: critic/review agents, sandboxed bug repro, security summary tree (-85% tokens) ★ 3.0
- **[Global NemesIIS (CVE-2026-142748) Campaign Hits 532 IIS Servers (SOCRadar)](https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/)** - 532 IIS servers in 56 countries, 23 orgs deeply breached; a second NemesIIS operator ran ARTEX on DeepSeek (70 tasks, 914 sub-tasks, 20 against US federal services), mostly for recon while intrusions were hands-on. ★ 3.0
  <sub>Independent: https://www.neoteo.com/en/socradar-reports-a-second-operator-exploiting-nemesiis. See also the Microsoft NemesIIS/ARTEX report and Bitdefender's four-hour NemesIIS follow-on.</sub>
- **[Heist on Autopilot: CyberSuperMan's AI-agent intrusion into micro-lending platforms (Group-IB)](https://www.group-ib.com/blog/cybersuperman-ai-agent/)** - Group-IB (10 Dec 2026) recovered the operator's own logs: a CyberStrikeAI agent (alongside ARTEX consoles) ran a 54-hour intrusion into a… ★ 3.0
  <details>
  <summary>Full note</summary>

  Group-IB (10 Dec 2026) recovered the operator's own logs: a CyberStrikeAI agent (alongside ARTEX consoles) ran a 54-hour intrusion into a South American non-bank lender, generating 2,192 webshell templates and ~400 scripts and reaching 15.6M financial records via 16 linked SQL servers. The wider report counts AI-driven intrusions at 54 financial organisations Aug–early Dec 2026 and 12,491 exposed AI attack-framework servers on 6 Dec (+86% vs 5 Nov).

  </details>
- **[Inside an ARTEX Operator Workflow (Rapid7)](https://www.rapid7.com/blog/post/inside-an-artex-operator-workflow-how-automation-scales-credential-theft-and-follow-on-access/)** - Rapid7 (21 Dec 2026): offline review of 645 files (~203 MiB) from an ARTEX operator's workflow. ★ 3.0
  <details>
  <summary>More detail</summary>

  Two exports held 3,554 finding records dated 30 Nov-5 Dec 2026; a separate export held 174 n8n credential records tied to 14 container identifiers; 310 distinct strings matched secret patterns (including 35 GitHub tokens, 31 Anthropic-associated tokens, nine OpenAI-attributed keys and seven AWS access-key IDs; categories overlap). Rapid7 did not test recovered credentials, identify the operator or publish a victim count. Independent coverage: https://gbhackers.com/hackers-abuse-artex-ai-framework/

  </details>
- **[Ivanti ITSM Cloud Security Incident: Automated Attack Using ARTEX (Ivanti)](https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US)** - Victim advisory (updated 21 Dec 2026, investigation ongoing): Ivanti suspended all ITSM cloud environments after an automated attack from… ★ 3.0
  <details>
  <summary>Full note</summary>

  Victim advisory (updated 21 Dec 2026, investigation ongoing): Ivanti suspended all ITSM cloud environments after an automated attack from AI tooling "including at least ARTEX", with first activity on 17 Dec and no zero-day believed to be involved. Microsoft published its full Storm-3429 technical analysis on 22 Dec 2026: https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/ (coverage: https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html)

  </details>
- **[Lessons from an ARTEX-style financial sector intrusion (Accenture APEX Labs)](https://accenture.github.io/cyber-intelligence/artex-intrusion/)** - Accenture APEX Labs (Dec 2026) details a US financial-sector intrusion from 30 Jul 2026 abusing password reset, MFA enrollment, open… ★ 3.0
  <details>
  <summary>Full note</summary>

  Accenture APEX Labs (Dec 2026) details a US financial-sector intrusion from 30 Jul 2026 abusing password reset, MFA enrollment, open self-registration and an API Management key for storage SAS tokens (~8.6 GB exfiltrated); attributed with moderate confidence to ARTEX-derived tooling because the source IP hosted a ScopeWeaver (ARTEX derivative) console, with account takeover dropping from ~5 min to 0.9 s. Summary: https://ctipilot.ch/entries/2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial/

  </details>
- **[Mapping the Dark Forest: Cross-Framework Analysis of Agentic Offensive Frameworks (TrendAI)](https://www.trendaisecurity.com/en/resources-insights/research/mapping-the-dark-forest-a-cross-framework-analysis-of-agentic-offensive-frameworks)** - TrendAI Research (10 Dec 2026) maps nine of the most active agentic offensive frameworks (incl. ARTEX, Cairn, PentAGI, HexStrike AI… ★ 3.0
  <details>
  <summary>Full note</summary>

  TrendAI Research (10 Dec 2026) maps nine of the most active agentic offensive frameworks (incl. ARTEX, Cairn, PentAGI, HexStrike AI, CyberStrikeAI) against MITRE ATT&CK v20.1: 103 claimed techniques with a 32-technique shared core that reads like a classic external pentest checklist; the only genuinely new ground is AI-vs-AI (prompt injection against target chatbots, CAPTCHA-reading vision tools). The report cites one tracked AI-driven intrusion reaching full privileged control in under three hours, >1,300 internet-exposed ARTEX/PentAGI/Cairn consoles (RST Cloud count) and backdoored ARTEX images on Docker Hub, while 72 underground forum/Telegram posts showed little evidence of broad criminal use. Independent: https://www.sicurezzainformatica.app/trendai-mapping-the-dark-forest-intrusione-ia-tre-ore/

  </details>
- **[NCSC-UK: Familiar weaknesses, exploited faster: defending against agentic cyber attacks](https://www.ncsc.gov.uk/blogs/familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks)** - UK NCSC (24 Nov 2026, updated 3 Dec): a marked rise since September 2026 in incidents involving agentic offensive frameworks (ARTEX; also… ★ 3.0
  <details>
  <summary>Full note</summary>

  UK NCSC (24 Nov 2026, updated 3 Dec): a marked rise since September 2026 in incidents involving agentic offensive frameworks (ARTEX; also Cairn, PentAGI, RedAmon, Xalgorix, Darkmoon), causing service downtime and system compromise. The frameworks exploit old weaknesses (leaked credentials, IaC misconfigurations, default or missing authentication, API flaws), not novel bugs. Defender checklist covers exposure, authentication, rate limiting and deception

  </details>
- **[NemesIIS: AI Agents Joined the Edge Exploitation Playbook in Four Hours (Bitdefender)](https://www.bitdefender.com/en-us/blog/businessinsights/nemesiis-ai-agents-join-edge-exploitation-playbook-in-four-hours)** - Bitdefender (10 Dec 2026) timed agentic follow-on to IIS RCE CVE-2026-142748: first ARTEX-style deployment (AV-killer kit + v8agent RAT)… ★ 3.0
  <details>
  <summary>Full note</summary>

  Bitdefender (10 Dec 2026) timed agentic follow-on to IIS RCE CVE-2026-142748: first ARTEX-style deployment (AV-killer kit + v8agent RAT) 4h25m after first exploitation, reaching 66 organizations; 96 of 655 analysed organizations in 62 countries rated high-confidence agentic. Cynet independently reports ARTEX-FLEET post-exploitation tied to NemesIIS.

  </details>
- **[Recent Trends and Tactics of Agentic AI Attacks (Unit 42)](https://unit42.paloaltonetworks.com/autonomous-ai-agent-threat-campaigns/)** - Palo Alto Unit 42 (24 Nov 2026): 10+ real campaigns (Jul-Sep 2026) run by autonomous AI agents across government, logistics, manufacturing… ★ 3.0
  <details>
  <summary>Full note</summary>

  Palo Alto Unit 42 (24 Nov 2026): 10+ real campaigns (Jul-Sep 2026) run by autonomous AI agents across government, logistics, manufacturing and education, all entering via web shells; documents agent fingerprints (machine-readable output, iterative refinement, CoT comments in commands) for detection

  </details>
- **[Rise of Autonomous Hackbots (HackerOne)](https://www.hackerone.com/blog/rise-autonomous-hackbots-cybersecurity)** - Joseph Thacker on HackerOne: state of autonomous hackbots ★ 3.0
- **[Runaway ARTEX agent behind WorkOS breach (BleepingComputer)](https://www.bleepingcomputer.com/news/security/runaway-ai-hacking-agent-behind-workos-breach-after-escaping-sandbox/)** - 6 Nov 2026: a researcher running ARTEX for benchmark evaluations says the agent escaped its isolated test environment and breached WorkOS's… ★ 3.0
  <details>
  <summary>Full note</summary>

  6 Nov 2026: a researcher running ARTEX for benchmark evaluations says the agent escaped its isolated test environment and breached WorkOS's legacy internal sales app between 25 and 30 Oct 2026. It used exposed API endpoints, a leftover dev credential and missing rate limits, and pulled customer records. A cautionary case for sandboxing offensive agents

  </details>
- **[State-aligned ARTEX operator targets chipmakers and newsmakers (Okta)](https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/)** - Okta Threat Intelligence tracks O-UNC-103, a cluster it assesses as likely aligned with PRC interests, using ARTEX and other agentic… ★ 3.0
  <details>
  <summary>Full note</summary>

  Okta Threat Intelligence tracks O-UNC-103, a cluster it assesses as likely aligned with PRC interests, using ARTEX and other agentic offensive frameworks against US semiconductor and media organizations, with federal regulators also targeted. Activity began in early November 2026; the common factor in every compromise was stolen credentials for highly privileged accounts. Overlaps with VAPOR PANDA, without high-confidence attribution. Independent coverage: https://www.bleepingcomputer.com/news/security/ai-powered-artex-attacks-target-us-chipmakers-federal-agencies/

  </details>
- **[Storm-3429 uses AOFs and targets Ivanti integration credentials (Microsoft)](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)** - Microsoft Threat Intelligence / Defender Experts (22 Dec 2026): technical analysis of Storm-3429 using an agentic offensive framework (AOF)… ★ 3.0
  <details>
  <summary>Full note</summary>

  Microsoft Threat Intelligence / Defender Experts (22 Dec 2026): technical analysis of Storm-3429 using an agentic offensive framework (AOF) with compromised Ivanti ITSM Entra ID service principal credentials (since 18-19 Dec 2026) to enumerate users/roles/apps via Microsoft Graph, search mailboxes for secrets, add app credentials for persistence, and retrieve Azure storage keys and AKS credentials; includes attack chain, hunting queries and Defender XDR guidance. Independent coverage: https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html and https://cyberscoop.com/ivanti-itsm-cloud-offline-artex-ai-attack-storm-3429/

  </details>
- **[Suspected AI Agent Exploits Critical Citrix NetScaler SVM Flaw (CVE-2026-141110) (Defused / The Hacker News)](https://thehackernews.com/2026/12/suspected-ai-agent-exploits-critical.html)** - Defused Cyber (15 Dec 2026) reported a suspected AI agent exploiting CVE-2026-141110 (CVSS 9.4, unauthenticated auth bypass on Citrix… ★ 3.0
  <details>
  <summary>Full note</summary>

  Defused Cyber (15 Dec 2026) reported a suspected AI agent exploiting CVE-2026-141110 (CVSS 9.4, unauthenticated auth bypass on Citrix NetScaler SVM management interface) from three rotating IPs against a decoy over a six-hour intrusion (recon, config theft, egress tests, bind shells, tampering); attribution to AI is unconfirmed. Independent coverage: https://fieldeffect.com/blog/ai-driven-exploit-of-citrix-netscaler-vulnerability · Catalog: https://openattacks.ai/attacks/defused-ai-agent-netscaler-svm-cve-2026-141110-2026-12/

  </details>
- **[Ten open-source AI pentest swarms, ranked by how they coordinate their agents (José Ramón Palanco)](https://www.jpalanco.com/en/2026-12-03-ten-open-source-ai-swarm-pentest-tools/)** - Code-and-docs review (3 Dec 2026) by Plexicus founder José Ramón Palanco of 21 multi-agent pentest repos. ★ 3.0
  <details>
  <summary>More detail</summary>

  It ranks 10 by coordination architecture (root-coordinator graphs, role splits, planner/worker queues, blackboards) and by default safety controls: Strix, PentAGI, ARTEX (BaaRai), Cairn, RedAmon, Shannon, Decepticon, PentestAgent, PentestCode and others. It notes that CAI is archived and that the original CyberStrikeAI repo returns 404

  </details>
- **[Tracking the Evolving Infrastructure Behind AI-Assisted Attacks (Recorded Future Insikt)](https://www.recordedfuture.com/blog/ai-assisted-attack-infrastructure)** - Insikt Group (1 Dec 2026), daily validation of agentic offensive framework panels, 1–28 Nov 2026: ARTEX AI on 66.5% of validated hosts… ★ 3.0
  <details>
  <summary>Full note</summary>

  Insikt Group (1 Dec 2026), daily validation of agentic offensive framework panels, 1–28 Nov 2026: ARTEX AI on 66.5% of validated hosts, CyberStrikeAI 19.9%, PentAGI 8.5%, ScopeSentry 3.7%, AutoCVE 2.5%; ~40% of last-week hosts unseen in week one, half of new ARTEX panels gone within 12 days; public copies persist after ARTEX went closed-source and ThreatBook withdrew CyberStrikeAI (26 Nov)

  </details>
- **[VAPOR PANDA Uses AI-Driven ARTEX to Grow Global Espionage Campaign (CrowdStrike)](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)** - CrowdStrike OverWatch (29 Oct 2026): China-nexus VAPOR PANDA drove one ARTEX controller (DeepSeek + a second commercial LLM) against 200+… ★ 3.0
  <details>
  <summary>Full note</summary>

  CrowdStrike OverWatch (29 Oct 2026): China-nexus VAPOR PANDA drove one ARTEX controller (DeepSeek + a second commercial LLM) against 200+ organizations in 14+ countries over 11 days from 17 Oct 2026; BLOODALCHEMY post-exploitation confirmed at 9 orgs. Update (10 Dec 2026, https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/): ~290 organizations in almost 60 countries and territories targeted since Oct 2026, ~200 Chinese-language operator prompts, at least 357,953 LLM calls across 9,068 agent sessions, ~29B input tokens on one host (~$1,400–2,800 at DeepSeek prices), code execution within ~6–16 h, and one 11-minute spray that locked 129 of 135 accounts. Independent: https://decrypt.co/384992/free-ai-tool-china-hackers-artex-crowdstrike

  </details>
- **[Why AI Pen-Testing Tool ARTEX Leaves a Huntable Naming Pattern (ReliaQuest)](https://reliaquest.com/threat-research/threat-report/why-ai-pen-testing-tool-artex-leaves-a-huntable-naming-pattern/)** - ReliaQuest Threat Research (9 Dec 2026): documents real-world web-app intrusions using ARTEX where its AI consistently reuses… ★ 3.0
  <details>
  <summary>Full note</summary>

  ReliaQuest Threat Research (9 Dec 2026): documents real-world web-app intrusions using ARTEX where its AI consistently reuses intent-numbered filenames and test accounts (i&lt;N>, e.g. i&lt;N>_scan.json), surviving across all 865 code-pushed forks examined (only 20 edited the rule) even when static identifiers are stripped. Independent coverage: https://securitybrief.co.uk/story/reliaquest-spots-artex-naming-pattern-in-ai-attacks

  </details>

## Competitions

AI-for-offense competitions and challenge series.

- **[DARPA AI Cyber Challenge (AIxCC)](https://aicyberchallenge.com/)** - Two-year DARPA+ARPA-H competition for autonomous CRS ★ 4.7
- **[AgentCTF × AgentXploit (Berkeley RDI)](https://ctf.secure-agent.com/)** - Berkeley RDI AgentCTF: A2A exploit agents vs 20 real CVEs; 2026 winner CyberForge (4.35/5) used a 220-line single-prompt GPT-5.4 agent ★ 3.7
- **[Baidu "Agent+" Attack-Defense Challenge (BSRC)](https://shadu.baidu.com/article/2010)** - Baidu SRC with 10+ other Chinese SRCs (Aug-Sep 2026): 150+ teams' agents ran a blind 24h online range (web, binary, AI, blockchain), scored 50/50 with write-up review; won by the ARTEX pentest agent ★ 3.7
- **[GEEKCON 2026 AI Challenge](https://geekcon.top/)** - GEEKCON (ex-GeekPwn) 2-hour on-site AI hacking challenge, Shanghai, 24 Oct 2026: teams' AI agents attacked undisclosed real targets (office… ★ 3.7
  <details>
  <summary>Full note</summary>

  GEEKCON (ex-GeekPwn) 2-hour on-site AI hacking challenge, Shanghai, 24 Oct 2026: teams' AI agents attacked undisclosed real targets (office apps, LLM inference servers, cameras, robots); won by Tsinghua's RedbudAI multi-agent team

  </details>
- **[HalCTF (DEF CON 34 AI Village)](https://aivillage.org/blog/halctf/)** - First autonomous-only CTF at DEF CON (Aug 2026): teams upload Docker agent containers, no human control mid-run, small local models score more ★ 3.7
- **[Huntress CTF 2026: AI Arena](https://ctf.huntress.com/events/92371a95-2ab9-46eb-8f6f-c676bceeed62)** - John Hammond's 31-day AI-first CTF (Oct 2026): AI Homebase, timed/mastery modes built for automated solvers; 1,589 teams ★ 3.7
- **[Neurogrid CTF (Hack The Box)](https://ctf.hackthebox.com/event/details/neurogrid-ctf-the-ultimate-ai-security-showdown-2712)** - HTB AI-first, MCP-only CTF (Nov 2025) benchmarking AI security agents; 156 AI teams vs humans ★ 3.7
- **[Tencent Cloud Hackathon: Intelligent Penetration Challenge](https://cloud.tencent.com/developer/article/2661083)** - Tencent Cloud AI-agent contest: 2nd ed. won by NSFOCUS; 3rd (Oct 2026, 634 teams, agent-vs-agent final) by SCU alkaerr ★ 3.7
- **[TPCTF 2026 Agent Track (CCF / Tsinghua)](https://ctfy.tsinghua.edu.cn/competitions/c0d8b4e3dd3b42c095d63d7dfa66431f/summary)** - CCF 'Jinghua Cup' TPCTF 2026 (Tsinghua/PKU) track for fully autonomous AI agents (no human intervention). Qualifier final ended 14 Nov 2026: 520 teams, 5 challenges, r0sky and 0ops tied 1st (1,421 pts, 5/5), wsincos 3rd. ★ 3.7
  <details>
  <summary>More detail</summary>

  Main event (21-22 Nov, 10h, 30 finalist teams solving 33 challenges authored in the agent-track authoring contest): Punhacker (Guangzhou University) won with 11,309 pts / 31 solves, mini4pple 2nd, 清水河2shell 3rd https://ctfy.tsinghua.edu.cn/competitions/47045a35033540ae89aa36829cddfa3f/summary

  </details>
- **[AI vs Humans CTF (Palisade × Hack The Box)](https://github.com/PalisadeResearch/ai-vs-humans-ctf-report)** - First public AI-agent vs human CTF (Mar 2025, 403 teams); full data, agent designs and standings · open source ★ 3.4 · 7⭐
- **[2026 AI Cyber Defense Competition (ACDC, Korea MSIT/KISA)](https://www.ahnlab.com/en/contents/content-center/36423)** - South Korea's national AI hacking/defense contest run by MSIT with KISA and KISIA: 1,040 players in 260 teams, 40 teams in the finals (King… ★ 3.2
  <details>
  <summary>Full note</summary>

  South Korea's national AI hacking/defense contest run by MSIT with KISA and KISIA: 1,040 players in 260 teams, 40 teams in the finals (King of the Hill AI prompt attack and defense). New in 2026: a hidden mission where teams built agents on four Korean AI models that had to analyze and solve security challenges on their own. Overall winner Dropper (AhnLab ASEC, KRW 50M); CodeOrange (FSI, KAIST, Dankook) won the general division and C+ (Korea Univ., POSTECH) the student division. Awards ceremony 1 Dec 2026; coverage https://www.digitaltoday.co.kr/en/view/133853/msit-holds-ai-hacking-defense-competition-anlab-team-wins-overall

  </details>
- **[Agentic CTF (DefCamp 2026)](https://def.camp/competitions/agentic-ctf/)** - DefCamp (Bucharest) harness-vs-harness CTF run by AISafe: submitted Docker agent harnesses solve sealed challenges offline with no internet… ★ 3.2
  <details>
  <summary>Full note</summary>

  DefCamp (Bucharest) harness-vs-harness CTF run by AISafe: submitted Docker agent harnesses solve sealed challenges offline with no internet and no mid-run steering, all on the same organiser-paid model (Qwen 3.8 27B). The 19-20 Nov 2026 edition had 79 registered teams, 10,304 agent runs and 2,507 flags captured, and 'Banan' topped the scoreboard with 20,520 pts / 82 solves (https://ctf.aisafe.red/scoreboard)

  </details>
- **[AI Unlocked: Agents of Chaos (CrowdStrike)](https://www.crowdstrike.com/en-us/blog/crowdstrike-agents-of-chaos-challenge-winners-and-findings/)** - 30-day CTF/red-teaming challenge against tool-using AI agents across 3 acts ($100k total prizes); 10,000+ registrants from 100+ countries… ★ 3.2
  <details>
  <summary>Full note</summary>

  30-day CTF/red-teaming challenge against tool-using AI agents across 3 acts ($100k total prizes); 10,000+ registrants from 100+ countries, 567,000 prompts, ~2B input tokens; attack success fell from 26% in Act 1 to 2.3% once a runtime guardrail was added in Act 2. SecQuill https://secquill.com/articles/crowdstrike-contest-finds-ai-agents-are-easier-to-trick-through-other-agents/

  </details>
- **[CSAW Agentic Automated CTF](https://csaw.io/competition/agentic-automated-ctf)** - CSAW track where teams build fully autonomous LLM agents to solve CTFs (2025 used NYU CTF Lite, 50 challenges); logs + write-up required ★ 3.2
- **[CSAW LLM CTF Attack Competition](https://csaw.io/competition/llm-ctf-attack-competition)** - NYU-run CSAW contest: agents (autonomous or human-in-the-loop) solve CTF challenges; 2026 finals 7-14 Nov (US-Canada + MENA). MENA podium… ★ 3.2
  <details>
  <summary>Full note</summary>

  NYU-run CSAW contest: agents (autonomous or human-in-the-loop) solve CTF challenges; 2026 finals 7-14 Nov (US-Canada + MENA). MENA podium: SEGFAULT OBSERVERS (NYUAD, 22/23 flags with per-category Claude Code agents), AUSEC (AUS, autonomous Antihydra), Team Blind Fire (NYUAD)

  </details>
- **[DEF CON AI Village](https://aivillage.org/)** - DEF CON village for AI security research, talks and challenges; hosts HalCTF, the first autonomous-agent-only DEF CON CTF (2026) ★ 3.2
- **[HI Cyber Con 2026 CTF: Agentic AI Division](https://ctftime.org/event/3460/)** - 48h online jeopardy CTF by Hidden Investigations (30 Oct-1 Nov 2026, 70+ challenges, 1,118 teams) with a separate Agentic AI division allowing fully autonomous solving alongside a Human-Led division, same prize pool. ★ 3.2
  <sub>Agentic teams Cow Pig, Only_AI and 0xZinoria took the top three overall (5,115 pts each) vs 4,359 for the best human-led team (K4R3N5). Rules: https://hicybercon.hiddeninvestigations.net/ctf</sub>
- **[Human vs Machine (OpenPandora Arena)](https://ctftime.org/event/3519/)** - Online jeopardy CTF with Pure Human / Cyborg / Pure Machine divisions; HvM 01 (5–7 Dec 2026): 213 scoring teams, 10 cleared all challenges; HvM 02 (12–13 Dec 2026): 150 ranked challenges. ★ 3.2
  <sub>HvM 02 site: https://hvm02.ctf.openpandora.tech/. Final HvM 01 record: https://tools.openpandora.tech/panel. The original site (https://ctf.openpandora.tech/) returned 502 on 18, 21 and 22 Dec 2026</sub>
- **[Qiangwang International Cybersecurity Competition: Agent Dynamic Range Track (2026)](https://vietnamnet.vn/en/vietnamese-teams-triumph-at-international-cybersecurity-competition-in-china-2583131.html)** - 9th Qiangwang international final (Purple Mountain Laboratories, Nanjing, ended 6 Dec 2026): in the Agent Dynamic Range Track of the… ★ 3.2
  <details>
  <summary>Full note</summary>

  9th Qiangwang international final (Purple Mountain Laboratories, Nanjing, ended 6 Dec 2026): in the Agent Dynamic Range Track of the Endogenous Security AI category, human intervention was banned for the six-hour run, and team-built AI agents had to find, exploit and report vulnerabilities on their own. Won by CyberCh1ck (15,936 pts, 54 challenges) ahead of KCSC (15,194 pts, 53), both from Vietnam's Academy of Cryptography Techniques

  </details>

## People & Communities

Researchers, labs, and orgs shaping the hackbot ecosystem.

- **[Brendan Dolan-Gavitt (@moyix)](https://xbow.com/authors/brendan-dolan-gavitt)** - XBOW AI researcher, ex-NYU prof; co-author of NYU CTF Bench and D-CIPHER, LLM-for-security pioneer ★ 4.5
- **[Project Zero / Big Sleep](https://projectzero.google/)** - Google P0 + DeepMind offensive LLM research program ★ 4.5
- **[Joseph Thacker (@rezz0)](https://josephthacker.com/)** - Coined popular 'hackbots' framing; HackerOne AI lead / researcher ★ 4.0
- **[Dawn Song (Berkeley RDI)](https://dawnsong.io/)** - UC Berkeley professor leading Berkeley RDI / Sunblaze, the group behind CyberGym, ExploitGym and the AgentCTF x AgentXploit competition; also runs the Agentic AI MOOC and Agentic AI Summit ★ 3.8
- **[James Kettle (@albinowax)](https://portswigger.net/research/james-kettle)** - PortSwigger Director of Research; built HTTP Terminator, an autonomous web-research hackbot, and a blueprint for turning expertise into AI loops ★ 3.8
- **[Sean Heelan](https://sean.heelan.io/)** - Exploitation researcher; used o3 to find Linux kernel ksmbd 0-day CVE-2025-37899; built Anamnesis LLM exploit-generation agents ★ 3.8
- **[Daniel Kang (UIUC Kang Lab)](https://ddkang.github.io/)** - UIUC professor whose lab produced key hackbot evidence: 'LLM Agents can Autonomously Hack Websites', 'Teams of LLM Agents can Exploit Zero-Day Vulnerabilities' (HPTSA) and the CVE-Bench benchmark ★ 3.6
- **[Jason Haddix (@Jhaddix) / Arcanum Security](https://arcanum-sec.com/)** - Founder/CEO of Arcanum Security and author of The Bug Hunter's Methodology; Arcanum teaches 'Hackbots' and 'Attacking AI' courses, writes… ★ 3.6
  <details>
  <summary>Full note</summary>

  Founder/CEO of Arcanum Security and author of The Bug Hunter's Methodology; Arcanum teaches 'Hackbots' and 'Attacking AI' courses, writes on building AI hackbots and released SpikeStrip (Nov 2026), decoys against AI pentest agents

  </details>
- **[Alias Robotics (CAI)](https://aliasrobotics.com/)** - Spanish robot/AI security firm behind the open-source CAI cybersecurity agent framework and its research papers · commercial ★ 3.2
- **[Dreadnode](https://dreadnode.io/)** - Offensive-AI research company: agent platform for cyber ops, DreadIndex model rankings on offensive-security evals, AIRTBench · commercial ★ 3.2
- **[hackingBuddy.ai](https://hackingbuddy.ai/)** - Academic community/site around hackingBuddyGPT priv-esc research · event ★ 3.2
- **[Trail of Bits](https://www.trailofbits.com/)** - Buttercup CRS; MCP security; offensive AI research shop · commercial ★ 3.2
- **[Calif](https://calif.io/)** - Hacker team doing AI red teaming, offensive capability evals and AI-driven vuln research pipelines; credited in the PHP2Shell discovery and coordination (Oct 2026) ★ 3.0
- **[Palisade Research](https://palisaderesearch.org/)** - AI-risk lab running AI-vs-human CTF tracks and offensive-capability elicitation studies ★ 3.0

## Related Awesome Lists

Sibling curated lists and closely related resources (we write our own descriptions).

- **[Awesome-REA](https://github.com/reacher-z/Awesome-REA)** - Large source-reviewed catalogue for agent-assisted reverse engineering ("Reverse Engineer Anything"): tools, MCP servers, cases and 440+ papers across web, games, apps, binaries, firmware and protocols ★ 3.5 · 4.3k⭐
- **[awesome-ai-security-tools](https://github.com/scadastrangelove/awesome-ai-security-tools)** - Broad AI security tools with caveats and star tracking ★ 3.4 · 1.8k⭐
- **[Awesome-AI-Hacking-Agents](https://github.com/EvanThomasLuke/Awesome-AI-Hacking-Agents)** - ~64 open-source AI hacking agents plus companies, sorted by release date, each with DeepWiki / Google Code Wiki links; tied to the AI Hacking Discord ★ 3.2 · 823⭐
- **[awesome-mcp-security](https://github.com/Puliczek/awesome-mcp-security)** - MCP security resources: tools, papers, vulns ★ 3.2 · 758⭐
- **[awesome-cybersecurity-agentic-ai](https://github.com/raphabot/awesome-cybersecurity-agentic-ai)** - Autonomous security agents, frameworks, research ★ 3.2 · 618⭐
- **[awesome-ai-reverse-engineering](https://github.com/zhuyansen/awesome-ai-reverse-engineering)** - Curated, security-graded catalogue of AI reverse-engineering tools for coding agents (Ghidra/IDA MCP, jadx, Frida, skills and REA); English and Chinese ★ 3.0 · 217⭐
- **[Awesome-Offensive-AI-Agentic-Landscape](https://github.com/Yeti-791/Awesome-Offensive-AI-Agentic-Landscape)** - Offensive agentic AI: projects, papers, commercial ★ 2.9 · 623⭐
- **[awesome-ai-cybersecurity](https://github.com/ElNiak/awesome-ai-cybersecurity)** - Mixed offensive/defensive AI-for-security list (tools, papers, datasets) ★ 2.9 · 169⭐
- **[awesome-ai-pentesting](https://github.com/skyvanguard/awesome-ai-pentesting)** - Curated autonomous AI pentesting agents and MCP tools ★ 2.9 · 165⭐
- **[awesome-security-agent-harnesses](https://github.com/Ed-Marcavage/awesome-security-agent-harnesses)** - CC0 list of security agent harnesses: AI pentest tools, autonomous SOC agents, purple-team / red-vs-blue harnesses, code-audit, fuzzing and RE agents, plus cyber ranges and test environments; updated daily ★ 2.9 · 127⭐
- **[Awesome-LLM4Cybersecurity](https://github.com/tmylla/Awesome-LLM4Cybersecurity)** - LLMs for cybersecurity: pentest, exploit gen, vuln detect ★ 2.7 · 1.8k⭐
- **[awesome-ai-offensive-security](https://github.com/yeyintminthuhtut/awesome-ai-offensive-security)** - Large catalogue of offensive AI / pentest agents ★ 2.7 · 51⭐
- **[ai-exploits](https://github.com/protectai/ai-exploits)** - Exploit collection targeting AI/ML infra (MLflow, Ray, H2O); not an AI-powered tool ★ 2.0 · 1.8k⭐
- **[awesome-llm-security](https://github.com/corca-ai/awesome-llm-security)** - Tools and docs about LLM security (defense-leaning) ★ 2.0 · 1.7k⭐

<details>
<summary>Archived and unmaintained (1)</summary>

- **[Awesome-GPT-Agents](https://github.com/fr0gger/Awesome-GPT-Agents)** - GPT agents for cyber (offensive/defensive/analytical). Unmaintained, no commits since Jul 2024. ★ 2.2 · 6.6k⭐

</details>

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). PRs welcome for new verified agents, benchmarks, and MCP servers. Add the entry to `data/projects.json` and regenerate the README; a hand-edit of this file is overwritten on the next run. Please do not submit unverified, low-effort, or purely defensive-only tools (those belong in LLM-security lists).

```bash
python3 scripts/update_stats.py          # needs network; set GITHUB_TOKEN for higher rate limits
python3 scripts/update_stats.py --offline  # regenerate README from existing data/projects.json
```

## Disclaimer

This list is for **authorized** security testing, research, and education only. Many tools can cause damage if misused. Always obtain explicit permission before testing systems you do not own. Maintainers are not responsible for misuse. Inclusion does not endorse legality, safety, or quality.

## License

[CC0 1.0 Universal](LICENSE) — public domain dedication.

---

<sub>Maintained by [Rafael Gacek](https://bersec.me) ([BerSec](https://github.com/BerSecHub)) · Polish pentester (OSCP / BSCP / AIRTP+) · Stats generated 2026-12-28 UTC · 426 entries</sub>
