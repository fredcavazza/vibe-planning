# Vibe Planning

Harnais méthodologique allégé et plugin d’assistance au planning stratégique par l’IA générative : passer plus rapidement d’un signal faible ou d’une opportunité de marché à une *Big Idea* et trois accroches publicitaires, en **10 étapes séquentielles**.

## Organisation

- `methode/` : processus complet (`processus.md`) et instructions simplifiées des étapes 0 à 10 (`instructions/`).
- `plugin/` : plugin autonome `vibe-planning` (manifestes ChatGPT et Claude, icône, 14 compétences, 11 gabarits, références communes et outil de vérification/packaging `tools/verifier_packager.py`).
- `plugin/distribution/` *(exclu de Git)* : archives ZIP locales de distribution.

## Vérification et packaging du plugin

```bash
python3 plugin/tools/verifier_packager.py
python3 plugin/tools/verifier_packager.py --package
```

## Informations

- Site web : [vibe-planning.fr](https://vibe-planning.fr/)
- Auteur : [Frédéric CAVAZZA](https://fredcavazza.net/)
- Licence : [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/)
