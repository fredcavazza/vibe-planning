#!/usr/bin/env python3
"""Vérifie le plugin Vibe Planning et peut générer une archive ZIP (--package)."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1] / "plugin"
CONTRACT = [
    "Entrées et vérifications",
    "Traitements",
    "Livrable et critères de réussite",
    "Arrêts et validation",
    "Transmission",
]
# Consigne propre au plugin, absente de la méthode.
VERSION_CHECK = (
    "Avant toute question, contrôler la version du plugin avec [mise-a-jour](../mise-a-jour/SKILL.md), "
    "sans bloquer le cadrage si la vérification est impossible.\n\n"
)
STATES = ["À faire", "En cours", "À valider", "Validé", "À réexaminer", "Sautée"]


def plugin_files(root: Path) -> list[Path]:
    base = [
        root / name
        for name in [
            "plugin.json",
            ".claude-plugin/plugin.json",
            "README.md",
            "CHANGELOG.md",
            "LICENSE",
        ]
    ]
    nested = [
        f
        for d in ["assets", "skills", "references", "templates"]
        for f in (root / d).rglob("*")
        if f.is_file() and f.name != ".DS_Store"
    ]
    return sorted(base + nested)


def parse_frontmatter(raw: str, label: str) -> dict:
    """Lit un en-tête limité à des paires « clé: valeur » sur une ligne (sans dépendance YAML)."""
    meta: dict[str, str] = {}
    for line in raw.strip().splitlines():
        match = re.fullmatch(r"([a-z][a-z-]*): (.+)", line)
        if not match or match[1] in meta:
            raise ValueError(f"Frontmatter invalide : {label} ({line!r})")
        value = match[2].strip()
        if value.startswith('"'):
            try:
                value = json.loads(value)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Guillemets invalides : {label}") from exc
        elif ": " in value or " #" in value or value[0] in "'[]{}&*!|>%@`,?-#":
            raise ValueError(f"Valeur à placer entre guillemets doubles : {label} ({match[1]})")
        meta[match[1]] = value
    return meta


def sections(text: str) -> dict[str, str]:
    parts = re.split(r"^## (.+)$", text, flags=re.M)
    return {title.strip(): body.strip() for title, body in zip(parts[1::2], parts[2::2])}


def archive_path(root: Path, version: str) -> Path:
    return root / "distribution" / f"vibe-planning-{version}.zip"


def archive_matches(root: Path, archive: Path) -> bool:
    expected = {p.relative_to(root).as_posix(): p.read_bytes() for p in plugin_files(root)}
    with zipfile.ZipFile(archive) as zf:
        names = zf.namelist()
        return sorted(names) == sorted(expected) and all(zf.read(n) == expected[n] for n in names)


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
    check(0 < len(interface.get("longDescription", "").strip()) <= 4000, "Description longue OpenAI (1 à 4 000 caractères)")
    check(0 < len(interface.get("defaultPrompt", "").strip()) <= 128, "Invite de démarrage OpenAI (1 à 128 caractères)")
    for key in ["logo", "composerIcon"]:
        check(interface.get(key) == "./assets/icon.png", f"Icône OpenAI : {key}")

    claude = json.loads((root / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    for key in ["name", "version", "description", "author", "license", "homepage"]:
        check(claude.get(key) == m[key], f"Manifestes concordants : {key}")
    check("extensions" not in claude, "Manifeste Claude sans clé extensions")
    check(claude.get("icon") == "./assets/icon.png", "Chemin de l’icône Claude")
    icon = (root / "assets/icon.png").read_bytes()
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
    check("support@vibe-planning.fr" in readme, "Adresse de support dans README.md")
    code = [f for f in root.rglob("*") if f.suffix in {".py", ".sh", ".js", ".ts"} and "distribution" not in f.parts]
    check(not code, "Aucun script dans le dossier du plugin")
    check("https://creativecommons.org/licenses/by-nd/4.0/" in readme, "Licence URL dans README.md")
    check("https://creativecommons.org/licenses/by-nd/4.0/" in license_text, "Licence URL dans LICENSE")

    skills = sorted((root / "skills").glob("*/SKILL.md"))
    check(len(skills) == 15, "15 compétences présentes (10 métier + 5 support)")
    names: list[str] = []
    descriptions: list[str] = []
    for skill_file in skills:
        text = skill_file.read_text(encoding="utf-8")
        parts = text.split("---", 2)
        check(len(parts) == 3 and not parts[0], f"Frontmatter présent : {skill_file.parent.name}")
        meta = parse_frontmatter(parts[1], skill_file.parent.name)
        check(set(meta) == {"name", "description"}, f"Champs YAML exacts : {skill_file.parent.name}")
        check(meta["name"] == skill_file.parent.name, f"Nom cohérent avec dossier : {meta['name']}")
        check(isinstance(meta["description"], str) and bool(meta["description"].strip()), f"Description renseignée : {meta['name']}")
        check("À utiliser " in meta["description"] and "Vibe Planning" in meta["description"], f"Déclenchement explicite : {meta['name']}")
        check("Vibe marketing" not in text and "Hors conception" not in text, f"Aucune mention interne : {meta['name']}")
        check("si la demande cite Vibe Planning" not in meta["description"] and "ou si un projet Vibe Planning est en cours" not in meta["description"], f"Déclenchement non générique : {meta['name']}")
        names.append(meta["name"])
        descriptions.append(meta["description"])
    check(len(names) == len(set(names)), "Unicité des noms de compétences")
    check(len(descriptions) == len(set(descriptions)), "Unicité des descriptions de compétences")

    init_text = (root / "skills/initialisation/SKILL.md").read_text(encoding="utf-8")
    update_text = (root / "skills/mise-a-jour/SKILL.md").read_text(encoding="utf-8")
    check(VERSION_CHECK in init_text, "Contrôle de version appelé à l’initialisation")
    check("Ne lancer aucune commande avant l’accord explicite" in update_text, "Mise à jour soumise à accord")
    check("https://vibe-planning.fr/" in update_text and "github.com" not in update_text and "raw.githubusercontent.com" not in update_text, "Site officiel comme référence unique de mise à jour")
    check("Dernière version : X.Y.Z" in update_text and "vibe-planning-X.Y.Z.zip" in update_text and "discordants" in update_text, "Cohérence version distribuée et archive annoncée")
    check("../../plugin.json" in update_text, "Manifeste portable utilisé pour déterminer la version installée")
    check("ne bloque jamais le projet" in update_text and "Ne jamais proposer de rétrograder" in update_text, "Contrôle non bloquant et pas de rétrogradation")

    rows = json.loads((root / "references/correspondance.json").read_text(encoding="utf-8"))
    check([r["etape"] for r in rows] == list(range(11)), "Correspondance des étapes 0 à 10")
    order = {r["livrable"]: r["etape"] for r in rows}
    for r in rows:
        skill_path = root / "skills" / r["skill"] / "SKILL.md"
        template_path = root / r["gabarit"]
        check(skill_path.is_file(), f"Skill présent : étape {r['etape']} ({r['skill']})")
        check(template_path.is_file(), f"Gabarit présent : étape {r['etape']} ({r['gabarit']})")
        stext = skill_path.read_text(encoding="utf-8")
        meta = parse_frontmatter(stext.split("---", 2)[1], r["skill"])
        check(f"Vibe Planning, étape {r['etape']} :" in meta["description"], f"Étape identifiée dans la description : {r['etape']}")
        if r["etape"] > 0:
            check("À utiliser dans un projet Vibe Planning pour " in meta["description"], f"Déclenchement métier limité à Vibe Planning : {r['etape']}")
        headings = re.findall(r"^## (.+)$", stext, re.M)
        check(headings == CONTRACT, f"Contrat 5 blocs : étape {r['etape']}")
        blocks = sections(stext)
        check(all(blocks[title] for title in CONTRACT), f"Blocs non vides : étape {r['etape']}")
        check(bool(re.search(r"^1\. \S", blocks["Traitements"], re.M)), f"Traitements numérotés : étape {r['etape']}")
        inputs = set(re.findall(r"`(livrables/[^`]+\.md)`", blocks["Entrées et vérifications"]))
        check(inputs == set(r["entrees"]), f"Entrées conformes à correspondance.json : étape {r['etape']}")
        check(all(order.get(i, 99) < r["etape"] for i in inputs), f"Entrées produites en amont : étape {r['etape']}")
        check(set(re.findall(r"`(livrables/[^`]+\.md)`", stext)) <= set(order), f"Livrables cités existants : étape {r['etape']}")
        template = template_path.read_text(encoding="utf-8")
        tblocks = sections(template)
        check(template.startswith("# ") and len(tblocks) >= 3, f"Gabarit structuré : étape {r['etape']}")
        check(all(tblocks.values()), f"Rubriques de gabarit non vides : étape {r['etape']}")
        check("../../references/execution.md" in stext, f"Lien règles communes : étape {r['etape']}")
        check(f"Sortie principale : `{r['livrable']}`" in stext, f"Sortie principale cohérente : étape {r['etape']}")
        check(f"../../{r['gabarit']}" in stext, f"Lien gabarit : étape {r['etape']}")
        check("**Validation humaine.** " in stext, f"Validation humaine : étape {r['etape']}")

    for doc_name in ["references/execution.md", "skills/suivi/SKILL.md", "templates/projet.md"]:
        text = (root / doc_name).read_text(encoding="utf-8")
        check(all(state in text for state in STATES), f"États d’avancement complets : {doc_name}")

    execution_text = (root / "references/execution.md").read_text(encoding="utf-8")
    reprise_text = (root / "skills/reprise/SKILL.md").read_text(encoding="utf-8")
    projet_text = (root / "templates/projet.md").read_text(encoding="utf-8")
    check(all(term in execution_text for term in ("dossier local", "espace cloud persistant", "espace temporaire", "ZIP de reprise", "écriture a été vérifiée")), "Gestion des trois modes de stockage et reprise")
    check("Mode de stockage et accès" in projet_text, "Mode de stockage dans le suivi du projet")
    check("ZIP de reprise" in reprise_text and "dernière copie" in reprise_text, "Reprise à partir des fichiers réellement accessibles")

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
            if "://" in target or target.startswith("mailto:"):
                continue
            rel = target.split("#", 1)[0]
            dst = (path.parent / rel).resolve() if rel else path.resolve()
            check(dst.is_relative_to(root.resolve()) and dst.is_file(), f"Lien autonome : {path.relative_to(root)} -> {target}")

    # Contrôles propres au dépôt, ignorés lorsque le plugin est isolé.
    method = root.parent / "methode/instructions"
    if method.is_dir():
        for r in rows:
            sources = list(method.glob(f"{r['etape']:02d}-*.md"))
            check(len(sources) == 1, f"Instruction de méthode unique : étape {r['etape']}")
            skill_text = (root / "skills" / r["skill"] / "SKILL.md").read_text(encoding="utf-8")
            skill_text = skill_text.replace("Lire les [règles communes](../../references/execution.md).\n\n", "")
            skill_text = skill_text.replace(f" [Gabarit](../../{r['gabarit']}).", "")
            skill_text = skill_text.replace(VERSION_CHECK, "")
            skill_text = skill_text.replace(" avec [reprise](../reprise/SKILL.md)", "")
            check(sources[0].read_text(encoding="utf-8").strip() == skill_text.strip(), f"Méthode et compétence identiques : étape {r['etape']}")
    marketplace = root.parent / ".claude-plugin/marketplace.json"
    if marketplace.is_file():
        entries = json.loads(marketplace.read_text(encoding="utf-8"))["plugins"]
        check([(e["name"], e["source"]) for e in entries] == [(m["name"], f"./{root.name}")], "Catalogue marketplace cohérent")

    return m["version"], checks


def package(root: Path, version: str) -> tuple[Path, str]:
    archive = archive_path(root, version)
    archive.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in plugin_files(root):
            zf.write(path, arcname=path.relative_to(root).as_posix())
    if not archive_matches(root, archive):
        raise ValueError("Archive générée non conforme aux sources")
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    return archive, digest


def main() -> int:
    parser = argparse.ArgumentParser(description="Vérifie et conditionne le plugin Vibe Planning.")
    parser.add_argument("--package", action="store_true", help="Génère l'archive ZIP dans distribution/.")
    args = parser.parse_args()

    try:
        version, checks = validate(ROOT)
        archive = archive_path(ROOT, version)
        if not args.package and archive.is_file():
            if not archive_matches(ROOT, archive):
                raise ValueError(f"Archive périmée : {archive.name} (relancer avec --package)")
            checks.append("Archive conforme aux sources")
    except Exception as exc:
        print(f"ÉCHEC : {exc}", file=sys.stderr)
        return 1

    print(f"OK — Vibe Planning v{version} : {len(checks)} contrôles réussis.")
    if not args.package and not archive.is_file():
        print(f"Archive absente : {archive.name} (à générer avec --package).")
    if args.package:
        archive, digest = package(ROOT, version)
        print(f"Archive : {archive}")
        print(f"SHA-256 : {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
