<div align="center">

# Awesome Craft Salesforce [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.

<img src="assets/craft-salesforce.svg" alt="Pixel-art workshop with a pipeline board, a CLI terminal and a record grid on a workbench, labelled CRAFT SALESFORCE" width="100%">

![Tools](https://img.shields.io/badge/tools-43-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-7-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-30.3k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Salesforce?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Salesforce?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce/commits/main)

</div>

Open-source tools can now cover a large part of a Salesforce development workflow: CLI and DX tools, Lightning Web Components, Apex frameworks and tests, DevOps and CI, data tools, client libraries, and AI integrations. Every GitHub entry below was checked on 2026-11-16. Check each project's licence before you connect it to a Salesforce org.

## Contents

- [Dashboard](#dashboard)
- [CLI and DX tools](#cli-and-dx-tools)
- [Lightning Web Components and UI](#lightning-web-components-and-ui)
- [Apex frameworks and testing](#apex-frameworks-and-testing)
- [DevOps and CI](#devops-and-ci)
- [Data tools](#data-tools)
- [Client libraries and mobile SDKs](#client-libraries-and-mobile-sdks)
- [AI and agent integrations](#ai-and-agent-integrations)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">43</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">7</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">30.3k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">15.8k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">23/43</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">9</span></h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-16. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-16. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-16. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">30.3k</span>) and combined forks (<span class="ev-est">15.8k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (43 of 43 entries for stars, 43 of 43 for forks).
- Pushed in the last 30 days (<span class="ev-est">23/43</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-17. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>Salesforce Lightning Design System</b></td><td>Lightning Web Components and UI</td><td align="right"><span class="ev-fact">3.7k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>LWC Recipes</b></td><td>Lightning Web Components and UI</td><td align="right"><span class="ev-fact">2.9k</span></td><td><code>████████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>simple-salesforce</b></td><td>Client libraries and mobile SDKs</td><td align="right"><span class="ev-fact">1.9k</span></td><td><code>██████████</code></td></tr>
<tr><td align="center">4</td><td><b>Lightning Web Components</b></td><td>Lightning Web Components and UI</td><td align="right"><span class="ev-fact">1.8k</span></td><td><code>██████████</code></td></tr>
<tr><td align="center">5</td><td><b>JSforce</b></td><td>Client libraries and mobile SDKs</td><td align="right"><span class="ev-fact">1.5k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">6</td><td><b>Apex Recipes</b></td><td>Apex frameworks and testing</td><td align="right"><span class="ev-fact">1.1k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">7</td><td><b>Salesforce Trigger Framework</b></td><td>Apex frameworks and testing</td><td align="right"><span class="ev-fact">1.1k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">8</td><td><b>Salesforce Extensions for VS Code</b></td><td>CLI and DX tools</td><td align="right"><span class="ev-fact">1.0k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">9</td><td><b>fflib Apex Common</b></td><td>Apex frameworks and testing</td><td align="right"><span class="ev-fact">1.0k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">10</td><td><b>Salesforce Lightning Design System for React</b></td><td>Lightning Web Components and UI</td><td align="right"><span class="ev-fact">993</span></td><td><code>█████</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "CLI and DX tools" : 1869
    "Lightning Web Components and UI" : 11667
    "Apex frameworks and testing" : 7691
    "DevOps and CI" : 1419
    "Data tools" : 2019
    "Client libraries and mobile SDKs" : 5109
    "AI and agent integrations" : 573
```

### Licences

![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-15-64748b?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-10-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-7-64748b?style=flat-square) ![Apache-2.0](https://img.shields.io/badge/Apache--2.0-6-64748b?style=flat-square) ![CC0-1.0](https://img.shields.io/badge/CC0--1.0-4-64748b?style=flat-square) ![AGPL-3.0](https://img.shields.io/badge/AGPL--3.0-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it with a Salesforce org.

## CLI and DX tools

The Salesforce CLI, the VS Code extensions, a code analyser and related DX plugins for formatting and project work.

- [Prettier Plugin for Apex](https://github.com/dangmai/prettier-plugin-apex) - Code formatter plugin that adds Apex support to Prettier. ![Stars](https://img.shields.io/github/stars/dangmai/prettier-plugin-apex?style=flat-square&label=%E2%AD%90)
- [Salesforce CLI](https://github.com/salesforcecli/cli) - Command-line interface for Salesforce development, published as the `sf` CLI. ![Stars](https://img.shields.io/github/stars/salesforcecli/cli?style=flat-square&label=%E2%AD%90)
- [Salesforce Code Analyzer](https://github.com/forcedotcom/code-analyzer) - Tool for scanning Salesforce projects for quality and security issues. The older sfdx-scanner repository redirects here. ![Stars](https://img.shields.io/github/stars/forcedotcom/code-analyzer?style=flat-square&label=%E2%AD%90)
- [Salesforce Extensions for VS Code](https://github.com/forcedotcom/salesforcedx-vscode) - Salesforce Extensions for Visual Studio Code, including support for Apex, Lightning Web Components, Visualforce and Salesforce DX. ![Stars](https://img.shields.io/github/stars/forcedotcom/salesforcedx-vscode?style=flat-square&label=%E2%AD%90)
- [Texei Salesforce CLI Plugin](https://github.com/texei/texei-sfdx-plugin) - Salesforce CLI plugin from Texei with additional project and metadata commands. This snapshot last saw a push on 2025-12-18. ![Stars](https://img.shields.io/github/stars/texei/texei-sfdx-plugin?style=flat-square&label=%E2%AD%90)

## Lightning Web Components and UI

The LWC engine, official recipes, lint and test tooling, the Lightning Design System, and unofficial Flow screen extensions.

- [E-Bikes LWC](https://github.com/trailheadapps/ebikes-lwc) - Sample Lightning Web Components and Experience Cloud application for a fictional electric-bicycle company. ![Stars](https://img.shields.io/github/stars/trailheadapps/ebikes-lwc?style=flat-square&label=%E2%AD%90)
- [ESLint Config for LWC](https://github.com/salesforce/eslint-config-lwc) - Opinionated ESLint configurations for Lightning Web Components projects. ![Stars](https://img.shields.io/github/stars/salesforce/eslint-config-lwc?style=flat-square&label=%E2%AD%90)
- [ESLint Plugin for LWC](https://github.com/salesforce/eslint-plugin-lwc) - Official ESLint rules for Lightning Web Components. ![Stars](https://img.shields.io/github/stars/salesforce/eslint-plugin-lwc?style=flat-square&label=%E2%AD%90)
- [Lightning Flow Components](https://github.com/UnofficialSF/LightningFlowComponents) - Collection of unofficial Flow screen and action extensions that can be installed into Flow Builder. GitHub reports no standard SPDX licence; a BSD-3-Clause-style licence file is in the tree. This snapshot last saw a push on 2026-05-15. ![Stars](https://img.shields.io/github/stars/UnofficialSF/LightningFlowComponents?style=flat-square&label=%E2%AD%90)
- [Lightning Web Components](https://github.com/salesforce/lwc) - Enterprise web-components foundation that powers Lightning Web Components, usable on the Salesforce platform and as LWC Open Source. GitHub reports no standard SPDX licence; an MIT licence file is in the tree. ![Stars](https://img.shields.io/github/stars/salesforce/lwc?style=flat-square&label=%E2%AD%90)
- [LWC Jest](https://github.com/salesforce/sfdx-lwc-jest) - Jest runner for Lightning Web Components in a Salesforce DX project. ![Stars](https://img.shields.io/github/stars/salesforce/sfdx-lwc-jest?style=flat-square&label=%E2%AD%90)
- [LWC Recipes](https://github.com/trailheadapps/lwc-recipes) - Collection of short code examples for Lightning Web Components on the Salesforce Platform, each showing how to carry out a specific task. ![Stars](https://img.shields.io/github/stars/trailheadapps/lwc-recipes?style=flat-square&label=%E2%AD%90)
- [LWC Recipes OSS](https://github.com/trailheadapps/lwc-recipes-oss) - Collection of short code examples for Lightning Web Components Open Source, off the Salesforce Platform. ![Stars](https://img.shields.io/github/stars/trailheadapps/lwc-recipes-oss?style=flat-square&label=%E2%AD%90)
- [Salesforce Lightning Design System](https://github.com/salesforce-ux/design-system) - CSS framework and design system for building user interfaces in the Salesforce Lightning style. The repository is archived. GitHub reports no standard SPDX licence; a BSD-3-Clause-style licence file is in the tree. This snapshot last saw a push on 2026-06-02. ![Stars](https://img.shields.io/github/stars/salesforce-ux/design-system?style=flat-square&label=%E2%AD%90)
- [Salesforce Lightning Design System for React](https://github.com/salesforce/design-system-react) - React implementation of the Salesforce Lightning Design System. ![Stars](https://img.shields.io/github/stars/salesforce/design-system-react?style=flat-square&label=%E2%AD%90)

## Apex frameworks and testing

Enterprise-pattern libraries, trigger frameworks, roll-up tools, test-data helpers, a logging library and official Apex recipes.

- [Apex Domain Builder](https://github.com/rsoesemann/apex-domainbuilder) - Framework for setting up Apex test data in a fluent, readable way. This snapshot last saw a push on 2026-02-23. ![Stars](https://img.shields.io/github/stars/rsoesemann/apex-domainbuilder?style=flat-square&label=%E2%AD%90)
- [Apex Metadata API](https://github.com/certinia/apex-mdapi) - Apex wrapper for the Salesforce Metadata API. This snapshot last saw a push on 2025-08-19. Stale: last push 2025-08-19, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/certinia/apex-mdapi?style=flat-square&label=%E2%AD%90)
- [Apex Recipes](https://github.com/trailheadapps/apex-recipes) - Library of concise Apex examples for common use cases, intended as a reference rather than a finished application. ![Stars](https://img.shields.io/github/stars/trailheadapps/apex-recipes?style=flat-square&label=%E2%AD%90)
- [Apex Rollup](https://github.com/jamessimone/apex-rollup) - Custom roll-up library for Salesforce that is designed to be fast, configurable and able to scale elastically, usable from Apex, flow or declaratively. ![Stars](https://img.shields.io/github/stars/jamessimone/apex-rollup?style=flat-square&label=%E2%AD%90)
- [AT4DX](https://github.com/apex-enterprise-patterns/at4dx) - Advanced Techniques for Salesforce DX Adoption, a framework that builds on the Apex Enterprise Patterns libraries. ![Stars](https://img.shields.io/github/stars/apex-enterprise-patterns/at4dx?style=flat-square&label=%E2%AD%90)
- [Declarative Lookup Rollup Summaries](https://github.com/SFDO-Community/declarative-lookup-rollup-summaries) - Community application, often called DLRS, for creating cross-object roll-up summaries declaratively. ![Stars](https://img.shields.io/github/stars/SFDO-Community/declarative-lookup-rollup-summaries?style=flat-square&label=%E2%AD%90)
- [fflib Apex Common](https://github.com/apex-enterprise-patterns/fflib-apex-common) - Common Apex library that supports the Apex Enterprise Patterns and related application structure. ![Stars](https://img.shields.io/github/stars/apex-enterprise-patterns/fflib-apex-common?style=flat-square&label=%E2%AD%90)
- [fflib Apex Common Sample Code](https://github.com/apex-enterprise-patterns/fflib-apex-common-samplecode) - Sample application that illustrates the fflib Apex Common library and the Apex Enterprise Patterns. ![Stars](https://img.shields.io/github/stars/apex-enterprise-patterns/fflib-apex-common-samplecode?style=flat-square&label=%E2%AD%90)
- [fflib Apex Mocks](https://github.com/apex-enterprise-patterns/fflib-apex-mocks) - Apex mocking framework for unit tests, with Stub API support. ![Stars](https://img.shields.io/github/stars/apex-enterprise-patterns/fflib-apex-mocks?style=flat-square&label=%E2%AD%90)
- [Force DI](https://github.com/apex-enterprise-patterns/force-di) - Generic dependency-injection library with support for injecting Apex, Visualforce, Lightning and Flow at runtime. ![Stars](https://img.shields.io/github/stars/apex-enterprise-patterns/force-di?style=flat-square&label=%E2%AD%90)
- [Hercules](https://github.com/test-zeus-ai/testzeus-hercules) - Open-source QA agent that tests Salesforce orgs, and any other web app, in a real browser from plain-language steps, reports only bugs it can reproduce, and exports passing runs as Playwright code. Licensed under AGPL-3.0. ![Stars](https://img.shields.io/github/stars/test-zeus-ai/testzeus-hercules?style=flat-square&label=%E2%AD%90)
- [Nebula Logger](https://github.com/jongpie/NebulaLogger) - Observability and logging library for Salesforce, built for use from Apex and related automation. ![Stars](https://img.shields.io/github/stars/jongpie/NebulaLogger?style=flat-square&label=%E2%AD%90)
- [Salesforce Trigger Framework](https://github.com/kevinohara80/sfdc-trigger-framework) - Minimal trigger framework for Salesforce Apex triggers. This snapshot last saw a push on 2023-03-07. Stale: last push 2024-03-27, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/kevinohara80/sfdc-trigger-framework?style=flat-square&label=%E2%AD%90)
- [Trigger Actions Framework](https://github.com/mitchspano/trigger-actions-framework) - Framework for partitioning, ordering and bypassing trigger logic for Salesforce Apex triggers. This snapshot last saw a push on 2026-03-02. ![Stars](https://img.shields.io/github/stars/mitchspano/trigger-actions-framework?style=flat-square&label=%E2%AD%90)

## DevOps and CI

Automation and pipeline tools for Salesforce projects, from org setup and incremental deployments to a CLI toolbox that also covers monitoring and documentation.

- [CumulusCI](https://github.com/SFDO-Tooling/CumulusCI) - Python framework, created by Salesforce.org, for portable automation of Salesforce org setup, testing, data and deployment, including continuous integration. ![Stars](https://img.shields.io/github/stars/SFDO-Tooling/CumulusCI?style=flat-square&label=%E2%AD%90)
- [SFDX Git Delta](https://github.com/scolladon/sfdx-git-delta) - Salesforce CLI plugin that builds incremental source-format deployment manifests and destructive-changes files from the difference between two Git commits. GitHub reports no standard SPDX licence; an MIT licence file is in the tree. ![Stars](https://img.shields.io/github/stars/scolladon/sfdx-git-delta?style=flat-square&label=%E2%AD%90)
- [sfdx-hardis](https://github.com/hardisgroupcom/sfdx-hardis) - CLI and visual toolbox for Salesforce development, including CI/CD, metadata backup, org monitoring and AI-assisted project documentation. Licensed under AGPL-3.0. ![Stars](https://img.shields.io/github/stars/hardisgroupcom/sfdx-hardis?style=flat-square&label=%E2%AD%90)

## Data tools

Official and community tools for importing, exporting, generating and inspecting Salesforce data.

- [Dataloader](https://github.com/forcedotcom/dataloader) - Official Salesforce Data Loader for importing and exporting data. ![Stars](https://img.shields.io/github/stars/forcedotcom/dataloader?style=flat-square&label=%E2%AD%90)
- [Salesforce Bulk API (Python)](https://github.com/heroku/salesforce-bulk) - Python interface to the Salesforce Bulk API. ![Stars](https://img.shields.io/github/stars/heroku/salesforce-bulk?style=flat-square&label=%E2%AD%90)
- [SFDX Data Move Utility](https://github.com/forcedotcom/SFDX-Data-Move-Utility) - Salesforce data migration tool, known as SFDMU, for moving data between orgs and populating environments. ![Stars](https://img.shields.io/github/stars/forcedotcom/SFDX-Data-Move-Utility?style=flat-square&label=%E2%AD%90)
- [Snowfakery](https://github.com/SFDO-Tooling/Snowfakery) - Tool for generating fake relational data, often used with CumulusCI to load sample datasets into Salesforce orgs. The repository is archived. This snapshot last saw a push on 2026-01-09. ![Stars](https://img.shields.io/github/stars/SFDO-Tooling/Snowfakery?style=flat-square&label=%E2%AD%90)
- [Workbench](https://github.com/forceworkbench/forceworkbench) - Web-based suite of tools for administrators and developers to interact with Salesforce organisations through the Force.com APIs. ![Stars](https://img.shields.io/github/stars/forceworkbench/forceworkbench?style=flat-square&label=%E2%AD%90)

## Client libraries and mobile SDKs

Language clients for the Salesforce APIs, plus the official iOS and Android mobile SDKs.

- [JSforce](https://github.com/jsforce/jsforce) - JavaScript library, for Node.js and the browser, that wraps Salesforce APIs including REST, SOAP, Bulk, Metadata, Streaming and Tooling. ![Stars](https://img.shields.io/github/stars/jsforce/jsforce?style=flat-square&label=%E2%AD%90)
- [Restforce](https://github.com/restforce/restforce) - Ruby client for the Salesforce REST API. ![Stars](https://img.shields.io/github/stars/restforce/restforce?style=flat-square&label=%E2%AD%90)
- [Salesforce Mobile SDK for Android](https://github.com/forcedotcom/SalesforceMobileSDK-Android) - Official Android SDK for building mobile applications that connect to Salesforce. GitHub reports no standard SPDX licence; a BSD-3-Clause-style licence file is in the tree. ![Stars](https://img.shields.io/github/stars/forcedotcom/SalesforceMobileSDK-Android?style=flat-square&label=%E2%AD%90)
- [Salesforce Mobile SDK for iOS](https://github.com/forcedotcom/SalesforceMobileSDK-iOS) - Official iOS SDK for building mobile applications that connect to Salesforce. GitHub reports no standard SPDX licence; a BSD-3-Clause-style licence file is in the tree. ![Stars](https://img.shields.io/github/stars/forcedotcom/SalesforceMobileSDK-iOS?style=flat-square&label=%E2%AD%90)
- [simple-salesforce](https://github.com/simple-salesforce/simple-salesforce) - Simple Salesforce REST API client for Python. GitHub reports no standard SPDX licence; an Apache 2.0 licence file is in the tree. ![Stars](https://img.shields.io/github/stars/simple-salesforce/simple-salesforce?style=flat-square&label=%E2%AD%90)

## AI and agent integrations

Official Agentforce and Salesforce DX MCP repositories. Both are archived; the DX MCP server reached end of life on 2 November 2026.

- [Salesforce Agentforce SDK](https://github.com/salesforce/agent-sdk) - Python SDK for creating, managing and deploying Agentforce agents and prompt templates in Salesforce. The repository is archived. This snapshot last saw a push on 2026-09-02. ![Stars](https://img.shields.io/github/stars/salesforce/agent-sdk?style=flat-square&label=%E2%AD%90)
- [Salesforce DX MCP Server](https://github.com/salesforcecli/mcp) - Model Context Protocol server that lets language models read, manage and operate Salesforce orgs through Salesforce DX tools. The repository is archived. The README states that the Salesforce DX local MCP server (@salesforce/mcp) reached end of life on 2 November 2026. ![Stars](https://img.shields.io/github/stars/salesforcecli/mcp?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Salesforce&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Salesforce&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
