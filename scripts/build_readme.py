"""Build the profile README for today's peashooter, plus one themed page per pea.

README.md        -> today's theme (by weekday in New York time)
themes/<pea>.md  -> every theme, so the side panel can link to each one

Edit README.template.md, then run:  python scripts/build_readme.py
"""
import base64
import sys
import urllib.parse
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent

# Monday first, matching datetime.weekday()
THEMES = [
    dict(key="original", name="Original", pea="peashooter-breeze", text="D4EE71", icon="88B53E", views="507A21"),
    dict(key="ice", name="Ice", pea="peashooter-ice", text="C9F0FF", icon="7CC8EE", views="3C8DC2"),
    dict(key="toxic", name="Toxic", pea="peashooter-toxic", text="E4FF5A", icon="9BE22C", views="5A9A1E"),
    dict(key="rock", name="Rock", pea="peashooter-rock", text="F2D894", icon="D9AA5E", views="A8783A"),
    dict(key="fire", name="Fire", pea="peashooter-fire", text="FFC93C", icon="F2662A", views="C23A16"),
    dict(key="agent", name="Agent Pea", pea="peashooter-agent", text="F2F2F5", icon="E6E6EA", views="3A3C46"),
    dict(key="plasma", name="Plasma Pea", pea="peashooter-plasma", text="8FF0FF", icon="6A74FF", views="4E54E4"),
]

# LinkedIn badge icon: a 16x16 pixel "in" logo whose tile takes the theme color
LINKEDIN_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16">'
    '<rect width="16" height="16" rx="2" fill="#{c}"/>'
    '<rect x="3" y="3" width="2" height="2" fill="#000"/>'
    '<rect x="3" y="6" width="2" height="7" fill="#000"/>'
    '<rect x="7" y="6" width="2" height="7" fill="#000"/>'
    '<rect x="9" y="6" width="3" height="2" fill="#000"/>'
    '<rect x="11" y="7" width="2" height="6" fill="#000"/>'
    "</svg>"
)


def linkedin_logo(color):
    b64 = base64.b64encode(LINKEDIN_SVG.format(c=color).encode()).decode()
    return "data%3Aimage%2Fsvg%2Bxml%3Bbase64%2C" + urllib.parse.quote(b64, safe="")


def panel(active, asset_prefix, page_prefix):
    """Column of boxed buttons, one per pea; each links to that pea's themed page."""
    rows = []
    for t in THEMES:
        label = f"{t['name']} (showing)" if t["key"] == active else t["name"]
        rows.append(
            f'<tr><td align="center"><a href="{page_prefix}{t["key"]}.md" title="{label}">'
            f'<img height="38" src="{asset_prefix}assets/{t["pea"]}.svg" alt="{t["name"]} theme" /></a></td></tr>'
        )
    return "<table>\n" + "\n".join(rows) + "\n</table>"


def render(template, theme, asset_prefix, page_prefix):
    k = theme["key"]
    folder = "assets/" if k == "original" else f"assets/themes/{k}/"
    values = {
        "PANEL": panel(k, asset_prefix, page_prefix),
        "PEA": f"assets/{theme['pea']}.svg",
        "NAME": theme["name"],
        "TEXT": theme["text"],
        "ICON": theme["icon"],
        "VIEWS": theme["views"],
        "LINKEDIN": linkedin_logo(theme["icon"]),
        "HEART": folder + "px-about.svg",
        "NYU": folder + "about-nyu-g.svg",
        "TA": folder + "about-ta-g.svg",
        "SSQRD": folder + "ssqrd-numbers-g3.svg",
        "A": asset_prefix,
    }
    out = template
    for key, val in values.items():
        out = out.replace("{{" + key + "}}", val)
    return out


def today_theme():
    return THEMES[datetime.now(ZoneInfo("America/New_York")).weekday()]


def main():
    if "--which" in sys.argv:
        print(today_theme()["name"])
        return
    template = (ROOT / "README.template.md").read_text()
    (ROOT / "README.md").write_text(render(template, today_theme(), "./", "./themes/"))
    (ROOT / "themes").mkdir(exist_ok=True)
    for t in THEMES:
        (ROOT / "themes" / f"{t['key']}.md").write_text(render(template, t, "../", "./"))


if __name__ == "__main__":
    main()
