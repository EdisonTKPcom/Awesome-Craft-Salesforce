#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": r[3] if len(r) > 3 and r[3] else "none",
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = '2026-11-16'
ACTIVE_SINCE = '2026-10-17'

C = [
    (
        'CLI and DX tools',
        None,
        [
            (
                'Prettier Plugin for Apex',
                'dangmai/prettier-plugin-apex',
                'Code formatter plugin that adds Apex support to Prettier.',
            ),
            (
                'Salesforce CLI',
                'salesforcecli/cli',
                'Command-line interface for Salesforce development, published as the `sf` CLI.',
            ),
            (
                'Salesforce Code Analyzer',
                'forcedotcom/code-analyzer',
                'Tool for scanning Salesforce projects for quality and security issues. The older sfdx-scanner repository redirects here.',
            ),
            (
                'Salesforce Extensions for VS Code',
                'forcedotcom/salesforcedx-vscode',
                'Salesforce Extensions for Visual Studio Code, including support for Apex, Lightning Web Components, Visualforce and Salesforce DX.',
            ),
            (
                'Texei Salesforce CLI Plugin',
                'texei/texei-sfdx-plugin',
                'Salesforce CLI plugin from Texei with additional project and metadata commands. This snapshot last saw a push on 2025-12-18.',
            ),
        ],
    ),
    (
        'Lightning Web Components and UI',
        None,
        [
            (
                'E-Bikes LWC',
                'trailheadapps/ebikes-lwc',
                'Sample Lightning Web Components and Experience Cloud application for a fictional electric-bicycle company.',
            ),
            (
                'ESLint Config for LWC',
                'salesforce/eslint-config-lwc',
                'Opinionated ESLint configurations for Lightning Web Components projects.',
            ),
            (
                'ESLint Plugin for LWC',
                'salesforce/eslint-plugin-lwc',
                'Official ESLint rules for Lightning Web Components.',
            ),
            (
                'Lightning Flow Components',
                'UnofficialSF/LightningFlowComponents',
                'Collection of unofficial Flow screen and action extensions that can be installed into Flow Builder. GitHub reports no standard SPDX licence; a BSD-3-Clause-style licence file is in the tree. This snapshot last saw a push on 2026-05-15.',
            ),
            (
                'Lightning Web Components',
                'salesforce/lwc',
                'Enterprise web-components foundation that powers Lightning Web Components, usable on the Salesforce platform and as LWC Open Source. GitHub reports no standard SPDX licence; an MIT licence file is in the tree.',
            ),
            (
                'LWC Jest',
                'salesforce/sfdx-lwc-jest',
                'Jest runner for Lightning Web Components in a Salesforce DX project.',
            ),
            (
                'LWC Recipes',
                'trailheadapps/lwc-recipes',
                'Collection of short code examples for Lightning Web Components on the Salesforce Platform, each showing how to carry out a specific task.',
            ),
            (
                'LWC Recipes OSS',
                'trailheadapps/lwc-recipes-oss',
                'Collection of short code examples for Lightning Web Components Open Source, off the Salesforce Platform.',
            ),
            (
                'Salesforce Lightning Design System',
                'salesforce-ux/design-system',
                'CSS framework and design system for building user interfaces in the Salesforce Lightning style. The repository is archived. GitHub reports no standard SPDX licence; a BSD-3-Clause-style licence file is in the tree. This snapshot last saw a push on 2026-06-02.',
            ),
            (
                'Salesforce Lightning Design System for React',
                'salesforce/design-system-react',
                'React implementation of the Salesforce Lightning Design System.',
            ),
        ],
    ),
    (
        'Apex frameworks and testing',
        None,
        [
            (
                'Apex Domain Builder',
                'rsoesemann/apex-domainbuilder',
                'Framework for setting up Apex test data in a fluent, readable way. This snapshot last saw a push on 2026-02-23.',
            ),
            (
                'Apex Metadata API',
                'financialforcedev/apex-mdapi',
                'Apex wrapper for the Salesforce Metadata API. This snapshot last saw a push on 2025-08-19.',
            ),
            (
                'Apex Recipes',
                'trailheadapps/apex-recipes',
                'Library of concise Apex examples for common use cases, intended as a reference rather than a finished application.',
            ),
            (
                'Apex Rollup',
                'jamessimone/apex-rollup',
                'Custom roll-up library for Salesforce that is designed to be fast, configurable and able to scale elastically, usable from Apex, flow or declaratively.',
            ),
            (
                'AT4DX',
                'apex-enterprise-patterns/at4dx',
                'Advanced Techniques for Salesforce DX Adoption, a framework that builds on the Apex Enterprise Patterns libraries.',
            ),
            (
                'Declarative Lookup Rollup Summaries',
                'afawcett/declarative-lookup-rollup-summaries',
                'Community application, often called DLRS, for creating cross-object roll-up summaries declaratively.',
            ),
            (
                'fflib Apex Common',
                'apex-enterprise-patterns/fflib-apex-common',
                'Common Apex library that supports the Apex Enterprise Patterns and related application structure.',
            ),
            (
                'fflib Apex Common Sample Code',
                'apex-enterprise-patterns/fflib-apex-common-samplecode',
                'Sample application that illustrates the fflib Apex Common library and the Apex Enterprise Patterns.',
            ),
            (
                'fflib Apex Mocks',
                'apex-enterprise-patterns/fflib-apex-mocks',
                'Apex mocking framework for unit tests, with Stub API support.',
            ),
            (
                'Force DI',
                'apex-enterprise-patterns/force-di',
                'Generic dependency-injection library with support for injecting Apex, Visualforce, Lightning and Flow at runtime.',
            ),
            (
                'Nebula Logger',
                'jongpie/NebulaLogger',
                'Observability and logging library for Salesforce, built for use from Apex and related automation.',
            ),
            (
                'Salesforce Trigger Framework',
                'kevinohara80/sfdc-trigger-framework',
                'Minimal trigger framework for Salesforce Apex triggers. This snapshot last saw a push on 2023-03-07.',
            ),
            (
                'Trigger Actions Framework',
                'mitchspano/apex-trigger-actions-framework',
                'Framework for partitioning, ordering and bypassing trigger logic for Salesforce Apex triggers. This snapshot last saw a push on 2026-03-02.',
            ),
        ],
    ),
    (
        'DevOps and CI',
        None,
        [
            (
                'CumulusCI',
                'SFDO-Tooling/CumulusCI',
                'Python framework, created by Salesforce.org, for portable automation of Salesforce org setup, testing, data and deployment, including continuous integration.',
            ),
            (
                'SFDX Git Delta',
                'scolladon/sfdx-git-delta',
                'Salesforce CLI plugin that builds incremental source-format deployment manifests and destructive-changes files from the difference between two Git commits. GitHub reports no standard SPDX licence; an MIT licence file is in the tree.',
            ),
            (
                'sfdx-hardis',
                'hardisgroupcom/sfdx-hardis',
                'CLI and visual toolbox for Salesforce development, including CI/CD, metadata backup, org monitoring and AI-assisted project documentation. Licensed under AGPL-3.0.',
            ),
        ],
    ),
    (
        'Data tools',
        None,
        [
            (
                'Dataloader',
                'forcedotcom/dataloader',
                'Official Salesforce Data Loader for importing and exporting data.',
            ),
            (
                'Salesforce Bulk API (Python)',
                'heroku/salesforce-bulk',
                'Python interface to the Salesforce Bulk API.',
            ),
            (
                'SFDX Data Move Utility',
                'forcedotcom/SFDX-Data-Move-Utility',
                'Salesforce data migration tool, known as SFDMU, for moving data between orgs and populating environments.',
            ),
            (
                'Snowfakery',
                'SFDO-Tooling/Snowfakery',
                'Tool for generating fake relational data, often used with CumulusCI to load sample datasets into Salesforce orgs. The repository is archived. This snapshot last saw a push on 2026-01-09.',
            ),
            (
                'Workbench',
                'forceworkbench/forceworkbench',
                'Web-based suite of tools for administrators and developers to interact with Salesforce organisations through the Force.com APIs.',
            ),
        ],
    ),
    (
        'Client libraries and mobile SDKs',
        None,
        [
            (
                'JSforce',
                'jsforce/jsforce',
                'JavaScript library, for Node.js and the browser, that wraps Salesforce APIs including REST, SOAP, Bulk, Metadata, Streaming and Tooling.',
            ),
            (
                'Restforce',
                'restforce/restforce',
                'Ruby client for the Salesforce REST API.',
            ),
            (
                'Salesforce Mobile SDK for Android',
                'forcedotcom/SalesforceMobileSDK-Android',
                'Official Android SDK for building mobile applications that connect to Salesforce. GitHub reports no standard SPDX licence; a BSD-3-Clause-style licence file is in the tree.',
            ),
            (
                'Salesforce Mobile SDK for iOS',
                'forcedotcom/SalesforceMobileSDK-iOS',
                'Official iOS SDK for building mobile applications that connect to Salesforce. GitHub reports no standard SPDX licence; a BSD-3-Clause-style licence file is in the tree.',
            ),
            (
                'simple-salesforce',
                'simple-salesforce/simple-salesforce',
                'Simple Salesforce REST API client for Python. GitHub reports no standard SPDX licence; an Apache 2.0 licence file is in the tree.',
            ),
        ],
    ),
    (
        'AI and agent integrations',
        None,
        [
            (
                'Salesforce Agentforce SDK',
                'salesforce/agent-sdk',
                'Python SDK for creating, managing and deploying Agentforce agents and prompt templates in Salesforce. The repository is archived. This snapshot last saw a push on 2026-09-02.',
            ),
            (
                'Salesforce DX MCP Server',
                'salesforcecli/mcp',
                'Model Context Protocol server that lets language models read, manage and operate Salesforce orgs through Salesforce DX tools. The repository is archived. The README states that the Salesforce DX local MCP server (@salesforce/mcp) reached end of life on 2 November 2026.',
            ),
        ],
    ),
]

INTRO = {'CLI and DX tools': 'The Salesforce CLI, the VS Code extensions, a code analyser and related DX plugins for formatting and project work.\n', 'Lightning Web Components and UI': 'The LWC engine, official recipes, lint and test tooling, the Lightning Design System, and unofficial Flow screen extensions.\n', 'Apex frameworks and testing': 'Enterprise-pattern libraries, trigger frameworks, roll-up tools, test-data helpers, a logging library and official Apex recipes.\n', 'DevOps and CI': 'Automation and pipeline tools for Salesforce projects, from org setup and incremental deployments to a CLI toolbox that also covers monitoring and documentation.\n', 'Data tools': 'Official and community tools for importing, exporting, generating and inspecting Salesforce data.\n', 'Client libraries and mobile SDKs': 'Language clients for the Salesforce APIs, plus the official iOS and Android mobile SDKs.\n', 'AI and agent integrations': 'Official Agentforce and Salesforce DX MCP repositories. Both are archived; the DX MCP server reached end of life on 2 November 2026.\n'}

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

RELATED = [
    ('Awesome Craft', 'Awesome-Craft', 'A curated list of open-source, self-hostable alternatives to popular SaaS tools.'),
    ('Awesome Craft 3DPrinting', 'Awesome-Craft-3DPrinting', 'A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.'),
    ('Awesome Craft Agents', 'Awesome-Craft-Agents', 'A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.'),
    ('Awesome Craft AI', 'Awesome-Craft-AI', 'A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.'),
    ('Awesome Craft BSC', 'Awesome-Craft-BSC', 'A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.'),
    ('Awesome Craft Creative', 'Awesome-Craft-Creative', 'A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.'),
    ('Awesome Craft CUDA', 'Awesome-Craft-CUDA', 'A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.'),
    ('Awesome Craft DeepSeek', 'Awesome-Craft-DeepSeek', 'A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.'),
    ('Awesome Craft DevOps', 'Awesome-Craft-DevOps', 'A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.'),
    ('Awesome Craft DNA', 'Awesome-Craft-DNA', 'A curated list of open-source tools for DNA, genomics and synthetic biology.'),
    ('Awesome Craft Dynamics365', 'Awesome-Craft-Dynamics365', 'A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.'),
    ('Awesome Craft Ethereum', 'Awesome-Craft-Ethereum', 'A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.'),
    ('Awesome Craft EV', 'Awesome-Craft-EV', 'A curated list of open-source software and hardware for electric vehicles and charging.'),
    ('Awesome Craft Hardware', 'Awesome-Craft-Hardware', 'A curated list of open-source tools for PCB, FPGA, ASIC and chip design.'),
    ('Awesome Craft Hyperliquid', 'Awesome-Craft-Hyperliquid', 'A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.'),
    ('Awesome Craft Jarvis', 'Awesome-Craft-Jarvis', 'A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.'),
    ('Awesome Craft Malaysia', 'Awesome-Craft-Malaysia', 'A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.'),
    ('Awesome Craft Mars', 'Awesome-Craft-Mars', 'A curated list of open-source tools and open data for Mars missions and settlement planning.'),
    ('Awesome Craft Neuro', 'Awesome-Craft-Neuro', 'A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.'),
    ('Awesome Craft Robotics', 'Awesome-Craft-Robotics', 'A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.'),
    ('Awesome Craft SAP', 'Awesome-Craft-SAP', 'A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.'),
    ('Awesome Craft SecondBrain', 'Awesome-Craft-SecondBrain', 'A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.'),
    ('Awesome Craft Solana', 'Awesome-Craft-Solana', 'A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.'),
    ('Awesome Craft Space', 'Awesome-Craft-Space', 'A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.'),
    ('Awesome Craft Starlink', 'Awesome-Craft-Starlink', 'A curated list of open-source tools for Starlink and other LEO satellite internet systems.'),
    ('Awesome Craft Web3', 'Awesome-Craft-Web3', 'A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.'),
]

def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# Awesome Craft Salesforce [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.

<img src="assets/craft-salesforce.svg" alt="Pixel-art workshop with a pipeline board, a CLI terminal and a record grid on a workbench, labelled CRAFT SALESFORCE" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Salesforce?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Salesforce?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce/commits/main)

</div>

Open-source tools can now cover a large part of a Salesforce development workflow: CLI and DX tools, Lightning Web Components, Apex frameworks and tests, DevOps and CI, data tools, client libraries, and AI integrations. Every GitHub entry below was checked on {AS}. Check each project's licence before you connect it to a Salesforce org.

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + "Read each project licence before you use it with a Salesforce org.\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    "[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Salesforce&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Salesforce&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
