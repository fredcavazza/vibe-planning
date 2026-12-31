---
name: initialisation
description: "Vibe Planning, étape 0 : cadrer un nouveau projet et organiser son espace de travail. À utiliser pour démarrer ou cadrer un projet Vibe Planning, notamment à partir d’un signal faible ou d’une opportunité de marché."
---

# Étape 0 : cadrer le projet

## Entrées et vérifications

Lire les [règles communes](../../references/execution.md).

- Demande initiale de l’utilisateur (signal faible, intuition, opportunité ou problématique) ;
- Documents éventuellement déjà fournis.

Avant toute question, contrôler la version du plugin avec [mise-a-jour](../mise-a-jour/SKILL.md), sans bloquer le cadrage si la vérification est impossible.

Vérifier d’abord si un dossier projet existe déjà ; dans ce cas, proposer de le reprendre avec [reprise](../reprise/SKILL.md) plutôt que d’en créer un nouveau.

## Traitements

1. Poser uniquement les questions indispensables manquantes, une à deux à la fois : problématique ou signal faible de départ, marque/offre ou marché étudié, territoire (France par défaut), période (trois dernières années par défaut), contraintes et critère de réussite.
2. Identifier avec l’utilisateur l’espace de travail autorisé (dossier local, espace cloud persistant ou, à défaut, espace temporaire). Vérifier que l’application y a réellement accès, puis créer le dossier du projet (`Projet AAAA-MM-JJ`, avec suffixe numérique en cas de collision) contenant `projet.md`, `documents/` et `livrables/`.
3. Déposer dans `documents/` les pièces fournies accessibles en conservant les originaux. Si le dossier est accessible à l’utilisateur, lui indiquer le chemin réel et afficher exactement : « Si vous avez des documents pertinents (ex : études de marché...), merci de les placer dans le répertoire "documents". » Sinon, l’inviter à joindre ses documents à la conversation ou à fournir leur emplacement autorisé.
4. Rédiger le cadrage dans `projet.md` (contexte, objectif, périmètre, documents reçus, hypothèses initiales, emplacement et mode de stockage, tableau de suivi des 10 étapes). Si l’espace est temporaire, préciser comment conserver les fichiers et reprendre le projet.

## Livrable et critères de réussite

Sortie principale : `projet.md` et l’arborescence (`documents/`, `livrables/`). [Gabarit](../../templates/projet.md).

Le cadrage précise le sujet, le territoire, la période, les contraintes, les documents disponibles et les premières hypothèses, sans exiger d’informations non encore connues (comme la cible finale).

## Arrêts et validation

Suspendre uniquement si la problématique ou le périmètre de base restent indéterminés ; proposer une reformulation ou deux options simples pour aider à trancher. Si l’écriture de fichier est impossible, fournir le contenu de `projet.md` prêt à conserver et le signaler.

**Validation humaine.** Faire valider le cadrage consigné dans `projet.md` avant de lancer l’étape 1.

## Transmission

Transmettre à l’étape 1 le cadrage validé dans `projet.md` ainsi que la liste des fichiers disponibles dans `documents/`.
