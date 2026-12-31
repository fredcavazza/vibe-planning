# Historique des versions

Synthèse des évolutions fonctionnelles du plugin Vibe Planning.

## 0.1.4 — 31 décembre 2026

- Vérification des mises à jour à partir de la version effectivement distribuée sur vibe-planning.fr et de l’archive annoncée, sans dépendance au dépôt de développement.
- Déclenchement des 15 compétences plus précis : une compétence correspond à l’action demandée ou à la prochaine étape autorisée, avec meilleure distinction des plugins homonymes.
- Gestion des livrables clarifiée pour les dossiers locaux, espaces cloud persistants et espaces temporaires : contrôle des accès, conservation des fichiers validés et reprise inter-conversations.
- Documentation, méthode, gabarit de suivi, manifestes et contrôles de packaging alignés.

## 0.1.3 — 30 décembre 2026

- Compétence de support `mise-a-jour` ajoutée (15 compétences au total) : contrôle de la version à l’initialisation et mise à jour proposée, lancée uniquement après accord.
- Descriptions des compétences simplifiées : conditions d’utilisation formulées positivement, mentions internes retirées.
- Règle de distinction avec les autres plugins généralisée dans les règles communes.
- Adresse de support ajoutée au README ; instructions d’installation et section « Données et sécurité » réécrites pour un usage public.
- Script de vérification déplacé hors du dossier du plugin, qui ne contient plus aucun code.

## 0.1.2 — 30 décembre 2026

- Déclenchement précisé pour les sept compétences restantes : les 14 compétences excluent désormais explicitement Vibe marketing.
- Entrée directe à une étape clarifiée : état « Sautée » ajouté dans `projet.md`, avec accord daté de l’utilisateur et mention de la pièce équivalente utilisée.
- Script de vérification étendu à ces deux points.

## 0.1.1 — 30 décembre 2026

- Entrées complétées aux étapes 6, 8, 9 et 10, afin que chaque étape lise les livrables dont elle dépend.
- Conduite à tenir à l’étape 1 lorsque la recherche web est indisponible.
- Cinq états d’avancement définis pour `projet.md`.
- Déclenchement précisé pour les sept compétences homonymes de Vibe marketing.
- Manifeste ChatGPT complété (description longue et icônes) ; icône déplacée dans `assets/`.
- Installation documentée et catalogue `marketplace.json` ajouté au dépôt.
- Script de vérification sans dépendance à Ruby, avec contrôle du contenu, des entrées et de l’archive.

## 0.1.0 — 30 décembre 2026

- Version initiale du plugin autonome Vibe Planning.
- 10 compétences métier séquentielles, de la qualification des sources (CRAAPO) à la *Big Idea* et 3 accroches publicitaires.
- 4 compétences de support (`initialisation`, `aide`, `suivi`, `reprise`).
- Suivi unifié dans `projet.md`, règles communes allégées et 11 gabarits Markdown.
- Manifestes compatibles ChatGPT (`plugin.json`) et Claude (`.claude-plugin/plugin.json`, avec icône).
