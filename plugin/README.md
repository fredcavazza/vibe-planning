# Vibe Planning

**Passez plus rapidement d’un signal faible ou d’une opportunité de marché à une *Big Idea*, avec l’IA pour analyser, et vous pour décider.**

Vibe Planning est un harnais méthodologique inspiré du *Vibe Coding* et du planning stratégique. Après un cadrage initial (étape 0), le parcours s’enchaîne en **10 étapes séquentielles**. Chaque étape produit un livrable court et sourcé à valider avant de passer à la suivante.

## Installation

- **Claude Code** (version 2.1.275 ou ultérieure) : saisir `/plugin install vibe-planning --marketplace fredcavazza/vibe-planning`.
- **Application Claude** : télécharger l’archive ZIP de la dernière version depuis la [page des versions](https://github.com/fredcavazza/vibe-planning/releases), puis l’importer depuis la gestion des plugins, si votre offre et votre organisation l’autorisent.
- **ChatGPT** : le manifeste `plugin.json` suit le format Agent Plugins ; l’installation dépend des options ouvertes sur votre compte.

Pour vérifier l’installation, demander : « Explique-moi la méthode Vibe Planning et ses limites. » Si d’autres plugins de marketing sont actifs, citer « Vibe Planning » dans vos demandes pour lever toute ambiguïté.

## Pour commencer

Décrivez simplement votre point de départ, par exemple :

> Aide-moi à cadrer un projet avec Vibe Planning : je vois monter une nouvelle pratique sur mon marché et je veux vérifier s’il y a une opportunité de campagne.

Autres demandes possibles :

- « Explique-moi la méthode Vibe Planning et ses limites. »
- « Reprends mon projet à partir de `projet.md`. »
- « Vérifie que Vibe Planning est à jour. »
- « Passe directement à l’étape 7 (Jobs to be done) à partir de cette opportunité. »

## Les 10 étapes du processus

| N° | Étape | Méthodes | Livrable |
| --- | --- | --- | --- |
| 1 | Collecter et qualifier les sources | CRAAPO | `01-sources.md` |
| 2 | Synthétiser | Synthèse pyramidale | `02-synthese-sources.md` |
| 3 | Analyser et dimensionner le marché | PESTEL, Porter, ordres de grandeur | `03-analyse-marche.md` |
| 4 | Explorer les évolutions | ARIS | `04-evolutions-marche.md` |
| 5 | Générer des opportunités | SCAMPER | `05-liste-opportunites.md` |
| 6 | Sélectionner et éprouver | Matrice attractivité × faisabilité, *rolestorming* | `06-opportunite-validee.md` |
| 7 | Formaliser les besoins | *Jobs to be done* (JTBD) | `07-analyse-besoins.md` |
| 8 | Segmenter et hiérarchiser | MASDA, potentiel × activabilité | `08-segments-clients.md` |
| 9 | Formuler l’insight | Tension consommateur, brief créatif | `09-insight-marche.md` |
| 10 | Définir une accroche publicitaire | *Big Idea* | `10-accroches-publicitaires.md` |

Les 5 compétences de support accompagnent le cadrage, l’orientation et la continuité dans un fichier unique `projet.md` (`initialisation`, `aide`, `suivi`, `reprise`) et vérifient que le plugin est à jour (`mise-a-jour`).

## Données et sécurité

- Le plugin contient uniquement des consignes, des gabarits et des références en texte, ainsi qu’une icône. Il n’embarque aucun script et ne transmet aucune donnée sur vous ou vos projets.
- À l’initialisation d’un projet, il demande à l’application de lire le numéro de la dernière version dans un fichier du dépôt GitHub. GitHub reçoit alors une requête web ordinaire. Si une version plus récente existe, la mise à jour est proposée ; dans Claude Code, les commandes `claude plugin` nécessaires ne sont lancées qu’avec votre accord.
- Le contenu de vos projets est traité par l’application d’IA que vous utilisez, selon ses propres conditions.
- La recherche web et l’accès aux fichiers reposent sur les outils et autorisations de votre application.
- Les livrables restent dans votre dossier local. Le plugin ne lance ni production finale ni diffusion de campagne.

## Limites

Les scénarios, opportunités, *jobs*, cibles et insights produits restent des hypothèses de travail tant qu’ils ne sont pas confrontés au terrain. Les rôles simulés (*rolestorming*) ne constituent pas des preuves clients.

## Support

Pour une question, un problème d’utilisation ou le signalement d’une faille de sécurité, écrire à [support@vibe-planning.fr](mailto:support@vibe-planning.fr), en précisant la version du plugin et l’application utilisée. Ne pas joindre de données confidentielles.

## Ressources

- [Catalogue des compétences](references/catalogue.md)
- [Règles communes d’exécution](references/execution.md)
- [Historique des versions](CHANGELOG.md)

Version : **0.1.3**  
Site web : [vibe-planning.fr](https://vibe-planning.fr/)  
Auteur : [Frédéric CAVAZZA](https://fredcavazza.net/)  
Licence : [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/)
