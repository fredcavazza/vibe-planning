#!/usr/bin/env python3
"""Vérifie le plugin Vibe Planning et peut générer une archive ZIP (--package)."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = [
    "Entrées et vérifications",
    "Traitements",
    "Livrable et critères de réussite",
    "Arrêts et validation",
    "Transmission",
]


def plugin_files(root: Path) -> list[Path]:
    base = [
        root / name
        for name in [
            "plugin.json",
            ".claude-plugin/plugin.json",
            ".claude-plugin/icon.png",
            "README.md",
            "CHANGELOG.md",
            "LICENSE",
        ]
    ]
    nested = [
        f
        for d in ["skills", "references", "templates"]
        for f in (root / d).rglob("*")
        if f.is_file() and f.name != ".DS_Store"
    ]
    return sorted(base + nested)


def parse_yaml_frontmatter(raw: str, label: str) -> dict:
    proc = subprocess.run(
        ["ruby", "-rjson", "-ryaml", "-e", "puts JSON.generate(YAML.safe_load(STDIN.read))"],
        input=raw,
        text=True,
        capture_output=True,
        check=True,
    )
    meta = json.loads(proc.stdout)
    if not isinstance(meta, dict):
        raise ValueError(f"Frontmatter invalide : {label}")
    return meta


def validate(root: Path) -> tuple[str, list[str]]:
    checks: list[str] = []

    def check(ok: bool, msg: str) -> None:
        if not ok:
            raise ValueError(msg)
        checks.append(msg)

    m = json.loads((root / "plugin.json").read_text(encoding="utf-8"))
    check(m["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", "Schéma Agent Plugins 1.0.0")
    check(bool(re.fullmatch(r"(?!.*(?:--|\.\.))[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?", m["name"])) and len(m["name"]) <= 64, "Nom du plugin")
    check(bool(re.fullmatch(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-[0-9A-Za-z.-]+)?", m["version"])), "Version SemVer valide")
    check(m["author"] == {"name": "Frédéric CAVAZZA"}, "Auteur identifié")
    check(m["license"] == "CC-BY-ND-4.0", "Licence CC-BY-ND-4.0")
    check(m["homepage"].startswith("https://"), "Homepage en https")

    interface = m["extensions"]["com.openai"]["interface"]
    check(len(interface["shortDescription"]) <= 30, "Sous-titre OpenAI <= 30 caractères")

    claude = json.loads((root / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    for key in ["name", "version", "description", "author", "license", "homepage"]:
        check(claude.get(key) == m[key], f"Manifestes concordants : {key}")
    check("extensions" not in claude, "Manifeste Claude sans clé extensions")
    check(claude.get("icon") == "./.claude-plugin/icon.png", "Chemin de l’icône Claude")
    icon = (root / ".claude-plugin/icon.png").read_bytes()
    width, height = (int.from_bytes(icon[i : i + 4], "big") for i in (16, 20))
    check(
        icon[:8] == b"\x89PNG\r\n\x1a\n" and width == height and 512 <= width <= 2048 and len(icon) < 2_000_000,
        "Icône PNG carrée de 512 à 2 048 pixels (< 2 Mo)",
    )

    for doc_name in ["README.md", "CHANGELOG.md", "LICENSE"]:
        text = (root / doc_name).read_text(encoding="utf-8")
        check("Frédéric CAVAZZA" in text or doc_name == "CHANGELOG.md", f"Auteur présent dans {doc_name}")
    readme = (root / "README.md").read_text(encoding="utf-8")
    license_text = (root / "LICENSE").read_text(encoding="utf-8")
    changelog = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    check(m["version"] in readme, "Version présente dans README.md")
    check(m["version"] in changelog, "Version présente dans CHANGELOG.md")
    check("https://creativecommons.org/licenses/by-nd/4.0/" in readme, "Licence URL dans README.md")
    check("https://creativecommons.org/licenses/by-nd/4.0/" in license_text, "Licence URL dans LICENSE")

    skills = sorted((root / "skills").glob("*/SKILL.md"))
    check(len(skills) == 14, "14 compétences présentes (10 métier + 4 support)")
    names: list[str] = []
    for skill_file in skills:
        text = skill_file.read_text(encoding="utf-8")
        parts = text.split("---", 2)
        check(len(parts) == 3 and not parts[0], f"Frontmatter présent : {skill_file.parent.name}")
        meta = parse_yaml_frontmatter(parts[1], skill_file.parent.name)
        check(set(meta) == {"name", "description"}, f"Champs YAML exacts : {skill_file.parent.name}")
        check(meta["name"] == skill_file.parent.name, f"Nom cohérent avec dossier : {meta['name']}")
        check(isinstance(meta["description"], str) and bool(meta["description"].strip()), f"Description renseignée : {meta['name']}")
        names.append(meta["name"])
    check(len(names) == len(set(names)), "Unicité des noms de compétences")

    rows = json.loads((root / "references/correspondance.json").read_text(encoding="utf-8"))
    check([r["etape"] for r in rows] == list(range(11)), "Correspondance des étapes 0 à 10")
    for r in rows:
        skill_path = root / "skills" / r["skill"] / "SKILL.md"
        template_path = root / r["gabarit"]
        check(skill_path.is_file(), f"Skill présent : étape {r['etape']} ({r['skill']})")
        check(template_path.is_file(), f"Gabarit présent : étape {r['etape']} ({r['gabarit']})")
        stext = skill_path.read_text(encoding="utf-8")
        headings = re.findall(r"^## (.+)$", stext, re.M)
        check(headings == CONTRACT, f"Contrat 5 blocs : étape {r['etape']}")
        check("../../references/execution.md" in stext, f"Lien règles communes : étape {r['etape']}")
        check(f"Sortie principale : `{r['livrable']}`" in stext, f"Sortie principale cohérente : étape {r['etape']}")
        check(f"../../{r['gabarit']}" in stext, f"Lien gabarit : étape {r['etape']}")
        check("**Validation humaine.** " in stext, f"Validation humaine : étape {r['etape']}")

    catalogue = (root / "references/catalogue.md").read_text(encoding="utf-8")
    for name in names:
        check(f"../skills/{name}/SKILL.md" in catalogue, f"Compétence au catalogue : {name}")

    for path in plugin_files(root):
        check(path.is_file() and not path.is_symlink(), f"Fichier ordinaire : {path.relative_to(root)}")
        if path.suffix != ".md":
            continue
        text = path.read_text(encoding="utf-8")
        check("/Users/" not in text and "/root/" not in text, f"Aucun chemin personnel : {path.relative_to(root)}")
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if "://" in target:
                continue
            rel = target.split("#", 1)[0]
            dst = (path.parent / rel).resolve() if rel else path.resolve()
            check(dst.is_relative_to(root.resolve()) and dst.is_file(), f"Lien autonome : {path.relative_to(root)} -> {target}")

    return m["version"], checks


def package(root: Path, version: str) -> tuple[Path, str]:
    dist = root / "distribution"
    dist.mkdir(parents=True, exist_ok=True)
    archive = dist / f"vibe-planning-{version}.zip"
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in plugin_files(root):
            zf.write(path, arcname=str(path.relative_to(root)))
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    return archive, digest


def main() -> int:
    parser = argparse.ArgumentParser(description="Vérifie et conditionne le plugin Vibe Planning.")
    parser.add_argument("--package", action="store_true", help="Génère l'archive ZIP dans distribution/.")
    args = parser.parse_args()

    try:
        version, checks = validate(ROOT)
    except Exception as exc:
        print(f"ÉCHEC : {exc}", file=sys.stderr)
        return 1

    print(f"OK — Vibe Planning v{version} : {len(checks)} contrôles réussis.")
    if args.package:
        archive, digest = package(ROOT, version)
        print(f"Archive : {archive}")
        print(f"SHA-256 : {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
