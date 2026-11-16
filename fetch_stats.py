#!/usr/bin/env python3
"""Fetch GitHub repo stats from public pages, atom feeds and shields.io.

The unauthenticated GitHub REST API is often rate-limited on this machine, so
this script prefers repository HTML, commits Atom feeds and linguist badges.
"""
import csv
import json
import re
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent
UA = "Awesome-Craft-Salesforce-stats (https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce)"
OUT = ROOT / "stats.tsv"
JSON_OUT = ROOT / "stats.json"

REPOS = ['dangmai/prettier-plugin-apex', 'salesforcecli/cli', 'forcedotcom/code-analyzer', 'forcedotcom/salesforcedx-vscode', 'texei/texei-sfdx-plugin', 'trailheadapps/ebikes-lwc', 'salesforce/eslint-config-lwc', 'salesforce/eslint-plugin-lwc', 'UnofficialSF/LightningFlowComponents', 'salesforce/lwc', 'salesforce/sfdx-lwc-jest', 'trailheadapps/lwc-recipes', 'trailheadapps/lwc-recipes-oss', 'salesforce-ux/design-system', 'salesforce/design-system-react', 'rsoesemann/apex-domainbuilder', 'financialforcedev/apex-mdapi', 'trailheadapps/apex-recipes', 'jamessimone/apex-rollup', 'apex-enterprise-patterns/at4dx', 'afawcett/declarative-lookup-rollup-summaries', 'apex-enterprise-patterns/fflib-apex-common', 'apex-enterprise-patterns/fflib-apex-common-samplecode', 'apex-enterprise-patterns/fflib-apex-mocks', 'apex-enterprise-patterns/force-di', 'jongpie/NebulaLogger', 'kevinohara80/sfdc-trigger-framework', 'mitchspano/apex-trigger-actions-framework', 'SFDO-Tooling/CumulusCI', 'scolladon/sfdx-git-delta', 'hardisgroupcom/sfdx-hardis', 'forcedotcom/dataloader', 'heroku/salesforce-bulk', 'forcedotcom/SFDX-Data-Move-Utility', 'SFDO-Tooling/Snowfakery', 'forceworkbench/forceworkbench', 'jsforce/jsforce', 'restforce/restforce', 'forcedotcom/SalesforceMobileSDK-Android', 'forcedotcom/SalesforceMobileSDK-iOS', 'simple-salesforce/simple-salesforce', 'salesforce/agent-sdk', 'salesforcecli/mcp']

def fetch(url, attempt=0, accept=None):
    headers = {"User-Agent": UA, "Accept": accept or "text/html,application/json;q=0.9,*/*;q=0.8"}
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=60) as res:
            return res.status, res.read(), dict(res.headers), res.geturl()
    except urllib.error.HTTPError as e:
        body = e.read()
        if e.code in (429, 403, 500, 502, 503, 504) and attempt < 6:
            wait = min(90, 5 * (2 ** attempt))
            print(f"retry {e.code} {url} in {wait}s", flush=True)
            time.sleep(wait)
            return fetch(url, attempt + 1, accept=accept)
        return e.code, body, dict(e.headers), url
    except Exception as e:
        if attempt < 5:
            wait = min(40, 3 * (2 ** attempt))
            print(f"retry error {e} {url} in {wait}s", flush=True)
            time.sleep(wait)
            return fetch(url, attempt + 1, accept=accept)
        return 0, str(e).encode(), {}, url


def parse_repo_html(html: str):
    m = re.search(
        r'<script type="application/json" data-target="react-app.embeddedData">(.*?)</script>',
        html,
        re.S,
    )
    if not m:
        return None
    try:
        payload = json.loads(m.group(1)).get("payload") or {}
    except json.JSONDecodeError:
        return None
    about = payload.get("sidebarAbout") or {}
    repo = about.get("repo") or {}
    license_info = repo.get("license") or {}
    return {
        "stars": about.get("stargazerCount"),
        "forks": about.get("forksCount"),
        "archived": bool(repo.get("isArchived")),
        "lic": license_info.get("spdxId") or ("none" if repo else None),
        "lic_name": license_info.get("name") or "",
        "description": about.get("description") or "",
        "is_private": bool(repo.get("isPrivate")),
        "is_mirror": bool(repo.get("isMirror")),
        "is_fork": bool(repo.get("isFork")),
        "default_branch": (repo.get("defaultBranchRef") or {}).get("name")
        or payload.get("refInfo", {}).get("name")
        or "",
    }


def last_push_from_atom(xml_bytes: bytes):
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError:
        return ""
    ns = {"a": "http://www.w3.org/2005/Atom"}
    updated = root.findtext("a:updated", default="", namespaces=ns) or ""
    if not updated:
        entry = root.find("a:entry", ns)
        if entry is not None:
            updated = entry.findtext("a:updated", default="", namespaces=ns) or ""
    return updated[:10]


def language_from_shields(repo: str):
    status, body, _, _ = fetch(f"https://img.shields.io/github/languages/top/{repo}.json", accept="application/json")
    if status != 200:
        return "none"
    try:
        data = json.loads(body.decode())
    except Exception:
        return "none"
    name = (data.get("name") or "").strip()
    msg = (data.get("message") or "").strip().lower()
    if not name or name.lower() in {"none", "unknown", "not found", "invalid", "error"}:
        return "none"
    if msg in {"not found", "invalid", "error", "none"}:
        return "none"
    lang = name
    if lang.lower() == "language" or "%" in lang:
        lang = data.get("message") or "none"
    if lang.lower() in {"not found", "invalid", "error", "none"}:
        return "none"
    return lang


def exists_ls_remote(url: str) -> bool:
    try:
        r = subprocess.run(
            ["git", "ls-remote", url, "HEAD"],
            capture_output=True,
            text=True,
            timeout=45,
        )
        return r.returncode == 0 and bool(r.stdout.strip())
    except Exception:
        return False


def title_lang(lang: str) -> str:
    if not lang or lang == "none":
        return "none"
    special = {
        "javascript": "JavaScript",
        "typescript": "TypeScript",
        "c++": "C++",
        "c#": "C#",
        "objective-c": "Objective-C",
        "objective-c++": "Objective-C++",
        "c": "C",
        "go": "Go",
        "css": "CSS",
        "html": "HTML",
        "php": "PHP",
        "vue": "Vue",
        "scss": "SCSS",
        "qml": "QML",
        "emacs lisp": "Emacs Lisp",
        "common lisp": "Common Lisp",
        "f#": "F#",
        "g-code": "G-code",
        "open scad": "OpenSCAD",
        "openscad": "OpenSCAD",
        "abap": "ABAP",
        "apex": "Apex",
        "cds": "CDS",
        "cap cds": "CDS",
        "shaderlab": "ShaderLab",
        "c#": "C#",
    }
    key = lang.lower()
    if key in special:
        return special[key]
    return lang[:1].upper() + lang[1:] if lang.islower() else lang


def fetch_readme(repo: str, branch: str):
    candidates = []
    if branch:
        candidates.append(branch)
    candidates += ["HEAD", "main", "master", "release"]
    seen = set()
    for ref in candidates:
        if ref in seen:
            continue
        seen.add(ref)
        for name in ("README.md", "README.MD", "readme.md", "README", "README.rst", "README.txt"):
            status, body, _, _ = fetch(f"https://raw.githubusercontent.com/{repo}/{ref}/{name}")
            if status == 200 and body:
                text = body.decode("utf-8", "replace")
                if text.startswith("404") and len(text) < 40:
                    continue
                return text[:8000], ref, name
    return "", "", ""


def fetch_repo(repo: str):
    row = {
        "requested": repo,
        "full": repo,
        "stars": None,
        "forks": None,
        "lic": "none",
        "lic_name": "",
        "lang": "none",
        "pushed": "",
        "archived": False,
        "description": "",
        "exists": False,
        "source": "html",
        "error": "",
        "final_url": "",
        "readme_head": "",
        "default_branch": "",
        "is_fork": False,
    }
    url = f"https://github.com/{repo}"
    row["exists"] = exists_ls_remote(f"https://github.com/{repo}.git")
    status, body, _, final = fetch(url)
    row["final_url"] = final
    if status != 200:
        row["error"] = f"html {status}"
        return row
    parsed = parse_repo_html(body.decode("utf-8", "replace"))
    if not parsed:
        row["error"] = "no embedded json"
        return row
    row.update({k: parsed[k] for k in parsed})
    status, atom, _, _ = fetch(f"https://github.com/{repo}/commits.atom", accept="application/atom+xml")
    if status == 200:
        row["pushed"] = last_push_from_atom(atom)
    else:
        row["error"] = (row["error"] + f" atom {status}").strip()
    row["lang"] = title_lang(language_from_shields(repo))
    if row["lic"] in (None, "", "NOASSERTION"):
        row["lic"] = row["lic"] or "none"
    readme, ref, name = fetch_readme(repo, row.get("default_branch") or "")
    if readme:
        # Keep a readable excerpt: first non-badge, non-heading-only paragraphs
        row["readme_head"] = readme
        row["readme_ref"] = f"{ref}:{name}"
    if row["lic"] in (None, ""):
        row["lic"] = "none"
    return row


def main():
    rows = []
    missing = []
    for repo in REPOS:
        print(f"==== {repo} ====", flush=True)
        row = fetch_repo(repo)
        print(
            f"{row['full']}\tstars={row['stars']}\tforks={row['forks']}\tlic={row['lic']}\t"
            f"lang={row['lang']}\tpushed={row['pushed']}\tarchived={row['archived']}\t"
            f"exists={row['exists']}\tfork={row.get('is_fork')}\tfinal={row.get('final_url')}\t"
            f"err={row['error']}",
            flush=True,
        )
        rows.append(row)
        if not row["exists"] or row["stars"] is None:
            missing.append(repo)
        time.sleep(0.25)

    with OUT.open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        for row in rows:
            stars = row["stars"] if row["stars"] is not None else ""
            forks = row["forks"] if row["forks"] is not None else ""
            w.writerow(
                [
                    row["requested"],
                    stars,
                    forks,
                    row["lic"] or "none",
                    row["lang"] or "none",
                    row["pushed"],
                    "1" if row["archived"] else "0",
                ]
            )
    # Do not persist full README bodies in a committed file if huge; stats.json is for us only and we can delete later
    slim = []
    for row in rows:
        r = dict(row)
        # keep first 2500 chars of readme for drafting
        r["readme_head"] = (r.get("readme_head") or "")[:2500]
        slim.append(r)
    JSON_OUT.write_text(json.dumps({"rows": slim, "missing": missing}, indent=2) + "\n")
    print(f"\nwrote {OUT} ({len(rows)} rows, {len(missing)} missing/incomplete: {missing})", flush=True)


if __name__ == "__main__":
    main()
