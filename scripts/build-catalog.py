#!/usr/bin/env python3
"""Rebuild the skill catalog in README.md and the count images in docs/.

Reads skills-catalog.tsv (skill, group, what it does) and the folders in skills/.
Only skills that are really in skills/ are listed. Run it after adding or removing a skill:

    python3 scripts/build-catalog.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONT = "-apple-system,Segoe UI,Helvetica,Arial,sans-serif"

# key: (title, short line for the image, one-line intro, card fill, title colour, text colour)
GROUPS = {
    "plan":    ("Plan & Build", "plan, test, debug, verify",
                "Task Orchestrator plus [Superpowers](https://github.com/obra/superpowers). Split the work, build it step by step, prove it works.",
                "#e0f2fe", "#0c4a6e", "#0369a1"),
    "spec":    ("Spec Kit", "spec before code",
                "From [github/spec-kit](https://github.com/github/spec-kit). Write the spec first, then build from it.",
                "#ede9fe", "#4c1d95", "#6d28d9"),
    "review":  ("Review & Writing", "review, docs, PRs, copy",
                "From [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli), plus our writing standard.",
                "#dcfce7", "#14532d", "#15803d"),
    "memory":  ("Memory", "remember past work",
                "From [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem). Needs the plugin: `npx claude-mem install`.",
                "#fef3c7", "#78350f", "#b45309"),
    "tools":   ("Skill Tools & Data", "find, check, Supabase",
                "Find and vet skills ([vercel-labs](https://github.com/vercel-labs/skills), [NVIDIA](https://github.com/NVIDIA/SkillSpector), [rebelytics](https://github.com/rebelytics/one-skill-to-rule-them-all)) and work with [Supabase](https://github.com/supabase/agent-skills).",
                "#e2e8f0", "#0f172a", "#334155"),
    "design":  ("Design & UI", "styles, taste, polish",
                "[UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), [Taste](https://github.com/Leonxlnx/taste-skill), [Impeccable](https://github.com/pbakaus/impeccable), [Agentation](https://github.com/benjitaylor/agentation), [Scroll World](https://github.com/oso95/scroll-world) and more.",
                "#ffe4e6", "#881337", "#be123c"),
    "ux":      ("UX Debate", "six expert viewpoints",
                "From [hueyexe/frontend-agent-skills](https://github.com/hueyexe/frontend-agent-skills). Looks at a design from several expert angles.",
                "#fce7f3", "#831843", "#be185d"),
    "wpdev":   ("WordPress Development", "plugins, blocks, themes",
                "Code-level work on plugins, blocks, themes, REST and WP-CLI. Start with `wordpress-router`.",
                "#dbeafe", "#1e3a8a", "#1d4ed8"),
    "wpsite":  ("WordPress Site Building", "pages, audits, SEO",
                "Build and edit live sites: Elementor, Figma or HTML to pages, audits and content. Most need the Respira MCP.",
                "#cffafe", "#164e63", "#0e7490"),
    "woo":     ("WooCommerce", "products, sales, checkout",
                "Run a store: catalog, pricing, campaigns and health checks.",
                "#fae8ff", "#701a75", "#a21caf"),
    "migrate": ("Builder Migrations", "move between page builders",
                "Move a site from one page builder to another. Each skill is named `migrate-<from>-to-<to>`.",
                "#ffedd5", "#7c2d12", "#c2410c"),
    "blender": ("Blender", "model, texture, light, render",
                "Blender 5.x by script or MCP. Start with `global-3d-architectural-rules` and `blender-core`.",
                "#fef9c3", "#713f12", "#a16207"),
    "art3d":   ("3D, Game Art & Web 3D", "Three.js, shaders, CAD",
                "Game art, shaders, 3D printing and Three.js for the web.",
                "#d1fae5", "#064e3b", "#047857"),
    "unreal":  ("Unreal & Archviz", "Unreal, interiors, maps",
                "Interactive architecture visuals in Unreal and on the web, plus interior and landscape design and Google Maps.",
                "#ccfbf1", "#134e4a", "#0f766e"),
    "video":   ("Video, Voice & Pitch", "Remotion, scripts, pitch",
                "Make videos in code with [Remotion](https://github.com/remotion-dev/skills), then script, voice and pitch them.",
                "#fee2e2", "#7f1d1d", "#b91c1c"),
    "bim":     ("Revit, Rhino & CAD", "BIM automation",
                "Automate Revit, Rhino and AutoCAD through their MCP tools. Some skills are written in Chinese.",
                "#e0e7ff", "#312e81", "#4338ca"),
    "arch":    ("Architecture Practice", "specs, codes, FF&E",
                "Office work for architects: specs, occupancy, zoning, cut sheets and quantities.",
                "#f1f5f9", "#0f172a", "#475569"),
}


def read_catalog():
    rows = {}
    for line in (ROOT / "skills-catalog.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        name, group, what = line.split("\t")
        if group not in GROUPS:
            sys.exit(f"skills-catalog.tsv: unknown group '{group}' for {name}")
        rows[name] = (group, what)
    return rows


def build():
    rows = read_catalog()
    present = sorted(p.name for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").is_file())
    missing = [n for n in present if n not in rows]
    if missing:
        sys.exit("Add these skills to skills-catalog.tsv first: " + ", ".join(missing))
    by_group = {g: [(n, w) for n, (grp, w) in rows.items() if grp == g and n in present] for g in GROUPS}
    by_group = {g: v for g, v in by_group.items() if v}
    total = sum(len(v) for v in by_group.values())

    # README: overview table, then one folded table per group.
    out = ["| Group | Skills | Use it for |", "|---|---:|---|"]
    for g, items in by_group.items():
        title, short = GROUPS[g][0], GROUPS[g][1]
        out.append(f"| [{title}](#{g}) | {len(items)} | {short[0].upper() + short[1:]} |")
    out.append("")
    for g, items in by_group.items():
        title, intro = GROUPS[g][0], GROUPS[g][2]
        out += [f'<details id="{g}">', f"<summary><b>{title}</b> ({len(items)})</summary>", "", intro, "",
                "| Skill | What it does |", "|---|---|"]
        out += [f"| `{n}` | {w} |" for n, w in items]
        out += ["", "</details>", ""]
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    text, n = re.subn(r"(<!-- catalog:start -->\n).*?(<!-- catalog:end -->)",
                      lambda m: m.group(1) + "\n".join(out) + m.group(2), text, flags=re.S)
    if n != 1:
        sys.exit("README.md needs one <!-- catalog:start --> ... <!-- catalog:end --> block")
    text = re.sub(r"<!-- count -->\d+<!-- /count -->", f"<!-- count -->{total}<!-- /count -->", text)
    text = re.sub(r"(alt=\"Digimo Skills: )\d+", rf"\g<1>{total}", text)
    text = re.sub(r"(alt=\")\d+ skill groups with \d+ skills", rf"\g<1>{len(by_group)} skill groups with {total} skills", text)
    readme.write_text(text, encoding="utf-8")

    # docs/banner.svg: keep the drawing, refresh the numbers.
    banner = ROOT / "docs" / "banner.svg"
    svg = re.sub(r"\d+ (skills installed|skills<|agent skills)", lambda m: f"{total} {m.group(1)}",
                 banner.read_text(encoding="utf-8"))
    banner.write_text(svg, encoding="utf-8")

    # docs/skill-groups.svg: one card per group.
    cols, w, h, gap, left, top = 4, 268, 88, 12, 40, 88
    rows_n = -(-len(by_group) // cols)
    height = top + rows_n * (h + gap) + 28
    cards = []
    for i, (g, items) in enumerate(by_group.items()):
        title, short, _, fill, dark, mid = GROUPS[g]
        x, y = left + (i % cols) * (w + gap), top + (i // cols) * (h + gap)
        cards.append(
            f'<g transform="translate({x} {y})"><rect width="{w}" height="{h}" rx="14" fill="{fill}"/>'
            f'<text x="20" y="38" font-weight="700" fill="{dark}">{title.replace("&", "&amp;")}</text>'
            f'<text x="20" y="66" fill="{mid}">{len(items)} · {short.replace("&", "&amp;")}</text></g>')
    (ROOT / "docs" / "skill-groups.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{height}" viewBox="0 0 1200 {height}" '
        f'role="img" aria-label="{len(by_group)} skill groups with {total} skills">\n'
        f'  <rect width="1200" height="{height}" rx="24" fill="#f8fafc"/>\n'
        f'  <g font-family="{FONT}">\n'
        f'    <text x="40" y="58" font-size="26" font-weight="700" fill="#0f172a">{len(by_group)} groups · {total} skills</text>\n'
        f'    <g font-size="18">\n      ' + "\n      ".join(cards) + "\n    </g>\n  </g>\n</svg>\n", encoding="utf-8")
    print(f"{total} skills in {len(by_group)} groups written to README.md and docs/.")


if __name__ == "__main__":
    build()
