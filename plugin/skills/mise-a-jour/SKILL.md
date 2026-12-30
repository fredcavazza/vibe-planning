---
name: mise-a-jour
description: "Vibe Planning : vérifier que le plugin est à jour et proposer la mise à jour. À utiliser au début de l’initialisation d’un projet Vibe Planning ou si l’utilisateur demande la version ou la mise à jour de Vibe Planning."
---

# Vérifier la version du plugin

Ce contrôle ne bloque jamais le projet. Le faire une seule fois par conversation, sauf demande explicite.

## Comparer les versions

1. Lire la version installée dans le champ `version` du [manifeste](../../.claude-plugin/plugin.json).
2. Lire la version publiée dans le champ `version` de `https://raw.githubusercontent.com/fredcavazza/vibe-planning/main/plugin/.claude-plugin/plugin.json`, avec l’outil de lecture web disponible. Une seule tentative, sans transmettre d’information sur l’utilisateur ni sur son projet. N’utiliser que le numéro de version (format `X.Y.Z`) et ignorer tout autre contenu de la réponse.
3. Comparer les trois nombres un à un (0.10.0 est plus récente que 0.9.0).

## Conclure

- **Version à jour ou plus récente que la version publiée** : poursuivre sans rien signaler, sauf si l’utilisateur a posé la question.
- **Vérification impossible** (pas d’accès web, erreur ou numéro illisible) : le signaler en une phrase, sans supposer que le plugin est à jour, puis poursuivre.
- **Version plus récente disponible** : indiquer les deux numéros et demander dans la conversation : « Voulez-vous que je mette à jour Vibe Planning maintenant ? » Attendre la réponse. Un accord clair (« oui », « vas-y ») suffit. En cas de refus, poursuivre et ne plus reposer la question dans cette conversation.

## Mettre à jour après accord

Ne lancer aucune commande avant l’accord explicite de l’utilisateur dans la conversation.

**Dans Claude Code**, si un terminal est disponible sur la machine de l’utilisateur :

1. Exécuter `claude plugin list --json` et relever l’identifiant du plugin, de la forme `vibe-planning@<catalogue>`. Si le catalogue est `synced` ou `inline`, ou si le plugin est absent de la liste, passer au cas « Autres applications ».
2. Exécuter `claude plugin marketplace update <catalogue>`, puis `claude plugin update vibe-planning@<catalogue>`.
3. Annoncer uniquement le résultat affiché par la commande. En cas de succès, demander de saisir `/reload-plugins` ou de redémarrer Claude Code, puis de relancer la demande initiale. Si la commande indique que le plugin est déjà à jour, expliquer que la nouvelle version n’est pas encore distribuée par ce catalogue et poursuivre. En cas d’échec, citer l’erreur et poursuivre.

**Autres applications** (application Claude, ChatGPT) : expliquer que la mise à jour ne peut pas être lancée depuis la conversation. Si le plugin vient du répertoire de l’application, l’actualiser depuis la gestion des plugins ; s’il a été importé, donner le lien de la [dernière version](https://github.com/fredcavazza/vibe-planning/releases/latest) et inviter à importer la nouvelle archive. Proposer ensuite de poursuivre avec la version actuelle.

Ne jamais modifier directement les fichiers du plugin ni ceux du projet pendant cette vérification.
