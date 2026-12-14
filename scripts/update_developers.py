#!/usr/bin/env python3
"""Regenerate _data/developers.yml from merged pull requests.

An active developer is anyone with at least min_prs pull requests merged into
a public tensor4all repository in the last window_days days. Pull requests,
not commits, because forks of upstream crates carry upstream commits. Display names,
affiliations, exclusions and extra people come from _data/developers_config.yml.
Only people listed in that table are shown; others are reported so that
someone can add them. A listed person without a name is shown by handle only.

Needs a GitHub token in GITHUB_TOKEN (or `gh auth token`). Only public
repositories are read, so private work never reaches the site.
"""

import datetime as dt
import json
import os
import subprocess
import sys
import unicodedata
import urllib.request

ORG = "tensor4all"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = os.path.join(ROOT, "_data", "developers_config.yml")
OUTPUT = os.path.join(ROOT, "_data", "developers.yml")


def token():
    t = os.environ.get("GITHUB_TOKEN")
    if t:
        return t
    return subprocess.check_output(["gh", "auth", "token"], text=True).strip()


def get(url, tok):
    req = urllib.request.Request(url, headers={
        "Authorization": f"Bearer {tok}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "tensor4all-site-developers",
    })
    with urllib.request.urlopen(req) as r:
        nxt = None
        for part in r.headers.get("Link", "").split(","):
            if 'rel="next"' in part:
                nxt = part[part.index("<") + 1:part.index(">")]
        return json.load(r), nxt


def paginate(url, tok):
    while url:
        page, url = get(url, tok)
        yield page


def load_config():
    # The config is a small, flat YAML file; parse it without third-party modules.
    cfg = {"window_days": 183, "min_prs": 1, "exclude": [], "people": {}}
    section, login = None, None
    with open(CONFIG, encoding="utf-8") as f:
        for raw in f:
            line = raw.split(" #")[0].rstrip()
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            indent = len(line) - len(line.lstrip())
            text = line.strip()
            if indent == 0:
                key, _, val = text.partition(":")
                val = val.strip()
                section = key
                if val:
                    cfg[key] = int(val)
            elif section == "exclude" and text.startswith("- "):
                cfg["exclude"].append(text[2:].strip().lower())
            elif section == "people" and indent == 2:
                login = text.split(":")[0].strip()
                cfg["people"][login.lower()] = {"login": login}
            elif section == "people" and indent == 4:
                key, _, val = text.partition(":")
                val = val.strip().strip('"')
                if key == "always":
                    val = val == "true"
                cfg["people"][login.lower()][key.strip()] = val
    return cfg


def quote(s):
    return '"' + str(s).replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    cfg = load_config()
    tok = token()
    today = dt.date.today()
    since = today - dt.timedelta(days=cfg["window_days"])
    counts = {}

    repos = [r for page in paginate(
        f"https://api.github.com/orgs/{ORG}/repos?type=public&per_page=100", tok)
        for r in page if not r["archived"]]
    for repo in repos:
        # Merged pull requests, not commits: forks of upstream crates carry
        # upstream commits whose authors never worked in tensor4all.
        url = (f"https://api.github.com/repos/{ORG}/{repo['name']}/pulls"
               "?state=closed&sort=updated&direction=desc&per_page=100")
        done = False
        for page in paginate(url, tok):
            for pr in page:
                if pr["updated_at"][:10] < since.isoformat():
                    done = True
                    break
                merged = pr.get("merged_at")
                user = pr.get("user") or {}
                if not merged or merged[:10] < since.isoformat() or user.get("type") != "User":
                    continue
                counts[user["login"]] = counts.get(user["login"], 0) + 1
            if done:
                break

    people, missing = [], []
    for login, n in counts.items():
        key = login.lower()
        if key in cfg["exclude"] or n < cfg["min_prs"]:
            continue
        info = cfg["people"].get(key)
        if info is None:
            missing.append(f"{login} ({n} PRs)")
            continue
        # No name in the table: show the GitHub handle only, never a guessed name.
        people.append({"login": login, "name": info.get("name") or login,
                       "affiliation": info.get("affiliation", "")})
    seen = {p["login"].lower() for p in people}
    for key, info in cfg["people"].items():
        if info.get("always") and key not in seen and key not in cfg["exclude"]:
            people.append({"login": info["login"], "name": info.get("name") or info["login"],
                           "affiliation": info.get("affiliation", "")})
    people.sort(key=lambda p: unicodedata.normalize("NFKD", p["name"].split()[-1])
                .encode("ascii", "ignore").decode().lower())

    if missing:
        # Only people listed in the config are shown; the rest wait for a name.
        print("Active but not in developers_config.yml (not shown):", ", ".join(missing), file=sys.stderr)
        summary = os.environ.get("GITHUB_STEP_SUMMARY")
        if summary:
            with open(summary, "a", encoding="utf-8") as f:
                f.write("Active but not shown, add them to _data/developers_config.yml: "
                        + ", ".join(missing) + "\n")

    lines = [
        "# Generated by scripts/update_developers.py. Do not edit by hand;",
        "# change _data/developers_config.yml instead.",
        f"updated: {today.isoformat()}",
        f"since: {since.isoformat()}",
        "people:",
    ]
    for p in people:
        lines.append(f"  - login: {quote(p['login'])}")
        lines.append(f"    name: {quote(p['name'])}")
        lines.append(f"    affiliation: {quote(p['affiliation'])}")
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"{len(people)} recent contributors since {since}; counts:",
          ", ".join(f"{k} {v}" for k, v in sorted(counts.items(), key=lambda x: -x[1])))


if __name__ == "__main__":
    main()
