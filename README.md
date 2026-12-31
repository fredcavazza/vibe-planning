# Vibe Planning

Harnais méthodologique de planning stratégique reposant sur l’IA générative : un plugin pour passer plus rapidement d’un signal faible ou d’une opportunité de marché à une *Big Idea* en **10 étapes séquentielles**.

## Organisation

- `methode/` : processus complet (`processus.md`) et instructions simplifiées des étapes 0 à 10 (`instructions/`).
- `plugin/` : plugin autonome `vibe-planning` (manifestes ChatGPT et Claude, icône, 15 compétences, 11 gabarits et références communes).
- `tools/verifier_packager.py` : outil de vérification et de packaging, non inclus dans le plugin.
- `.claude-plugin/marketplace.json` : catalogue permettant l’installation depuis ce dépôt.
- `plugin/distribution/` *(exclu de Git)* : archives ZIP locales de distribution.

## Installation

Dans Claude Code (version 2.1.275 ou ultérieure) :

```text
/plugin install vibe-planning --marketplace fredcavazza/vibe-planning
```

L’archive de la dernière version distribuée est disponible sur [vibe-planning.fr](https://vibe-planning.fr/). Les autres modes d’installation sont décrits dans le [README du plugin](plugin/README.md#installation).

## Vérification et packaging du plugin

Python 3.9 ou version ultérieure suffit, sans autre dépendance. Le contrôle échoue si l’archive de la version courante ne correspond plus aux sources ; l’option `--package` la régénère.

```bash
python3 tools/verifier_packager.py
python3 tools/verifier_packager.py --package
```

## Informations

- Site web : [vibe-planning.fr](https://vibe-planning.fr/)
- Auteur : [Frédéric CAVAZZA](https://fredcavazza.net/)
- Support : [support@vibe-planning.fr](mailto:support@vibe-planning.fr)
- Licence : [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/)
