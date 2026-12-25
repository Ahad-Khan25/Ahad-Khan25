"""Update the RECENT_ACTIVITY block in README.md using public GitHub repo metadata.

Failure-safe: if the API call fails or returns unexpected data, exits 0 without
modifying README.md so the profile never breaks.
"""
from __future__ import annotations

import json
import os
import re
import urllib.request
from pathlib import Path

USERNAME = "Ahad-Khan25"
README_PATH = Path(__file__).resolve().parents[1] / "README.md"
START_TAG = "<!-- RECENT_ACTIVITY:START -->"
END_TAG = "<!-- RECENT_ACTIVITY:END -->"
SKIP_REPOS = {USERNAME.lower(), "backend", "ml-house-price-prediction"}


def main() -> int:
    if not README_PATH.exists():
        return 0

    headers = {
        "User-Agent": f"{USERNAME}-profile-updater",
        "Accept": "application/vnd.github+json",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    url = f"https://api.github.com/users/{USERNAME}/repos?sort=pushed&per_page=12"
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as resp:
            repos = json.loads(resp.read().decode("utf-8"))
    except Exception as exc:
        print(f"Skipping update (network/API unavailable): {exc}")
        return 0

    if not isinstance(repos, list):
        return 0

    bullets = []
    for repo in repos:
        name = repo.get("name", "")
        if not name or name.lower() in SKIP_REPOS or repo.get("fork"):
            continue
        html_url = repo.get("html_url", f"https://github.com/{USERNAME}/{name}")
        desc = (repo.get("description") or "").strip()
        pushed = (repo.get("pushed_at") or "")[:10]
        lang = repo.get("language") or ""
        meta = " · ".join(x for x in (lang, f"updated {pushed}" if pushed else "") if x)
        line = f"- **[{name}]({html_url})**"
        if desc:
            line += f" — {desc}"
        if meta:
            line += f" *({meta})*"
        bullets.append(line)
        if len(bullets) == 4:
            break

    if not bullets:
        return 0

    block = (
        f"{START_TAG}\n"
        "### Recent Repository Updates\n\n"
        + "\n".join(bullets)
        + f"\n{END_TAG}"
    )

    text = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START_TAG) + r".*?" + re.escape(END_TAG), re.DOTALL)
    if not pattern.search(text):
        return 0

    updated = pattern.sub(block, text, count=1)
    if updated != text:
        README_PATH.write_text(updated, encoding="utf-8")
        print("Updated RECENT_ACTIVITY section.")
    else:
        print("No changes in RECENT_ACTIVITY section.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
