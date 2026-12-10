"""Generate a static SVG from real public GitHub REST API metrics."""
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen
from xml.sax.saxutils import escape


def api(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-assets", "X-GitHub-Api-Version": "2022-11-28"}
    if os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urlopen(Request("https://api.github.com" + path, headers=headers), timeout=30) as response:
        return json.load(response)


def metrics(username):
    profile = api(f"/users/{username}")
    repos = []
    page = 1
    while True:
        batch = api(f"/users/{username}/repos?type=owner&per_page=100&page={page}")
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    original = [repo for repo in repos if not repo.get("fork")]
    return [("PUBLIC REPOS", profile["public_repos"]), ("STARS EARNED", sum(repo["stargazers_count"] for repo in original)), ("FOLLOWERS", profile["followers"]), ("ORIGINAL REPOS", len(original))]


def render(values):
    cards = []
    for i, (label, value) in enumerate(values):
        x = 24 + i * 232
        cards.append(f'<g><rect x="{x}" y="56" width="216" height="91" rx="12" fill="#1d2c34" stroke="#34464e"/><rect x="{x+15}" y="73" width="4" height="13" rx="2" fill="url(#accent)"/><text x="{x+26}" y="84" font-size="11" font-weight="bold" letter-spacing=".8" fill="#A9BBD4">{escape(label)}</text><text x="{x+16}" y="125" font-size="32" font-weight="bold" fill="#e9f4ed">{value:,}</text></g>')
    return '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="182" viewBox="0 0 960 182" role="img" aria-label="Public GitHub repository statistics"><defs><linearGradient id="accent"><stop stop-color="#c9f97e"/><stop offset="1" stop-color="#78dfca"/></linearGradient></defs><rect width="960" height="182" rx="17" fill="#101a22"/><rect x="1" y="1" width="958" height="180" rx="16" fill="none" stroke="#34464e"/><g font-family="Arial,Helvetica,sans-serif"><text x="24" y="33" font-size="15" font-weight="bold" fill="#EAF4FF">GITHUB / PUBLIC ACTIVITY</text><text x="936" y="33" text-anchor="end" font-size="12" fill="#c9f97e">DAILY REFRESH</text>' + ''.join(cards) + '<text x="24" y="168" font-size="11" fill="#94A8C5">Stars exclude forked repositories. Public metrics only.</text></g></svg>'


if __name__ == "__main__":
    values = metrics(os.environ["PROFILE_USER"])
    Path("dist").mkdir(exist_ok=True)
    Path("dist/stats.svg").write_text(render(values), encoding="utf-8")
