---
name: analyse-marche
description: "Vibe Planning, étape 3 : analyser et dimensionner le marché (PESTEL, Porter, ordres de grandeur). Si la demande cite Vibe Planning ou un projet Vibe Planning en cours ; exclure Vibe marketing. Hors conception du plugin."
---

# Étape 3 : analyser et dimensionner le marché

## Entrées et vérifications

Lire les [règles communes](../../references/execution.md).

- `projet.md` ;
- Note de synthèse sourcée validée (`livrables/02-synthese-sources.md`) ;
- Corpus (`livrables/01-sources.md`) uniquement pour vérifier un point précis si nécessaire.

Vérifier que la note de synthèse est validée avant de démarrer l’analyse.

## Traitements

1. Dimensionner le marché à partir des données disponibles : périmètre, principaux ordres de grandeur chiffrés (taille, évolution, demande, acteurs clés). Privilégier les chiffres observés ; à défaut, donner une fourchette explicitement qualifiée d’estimation ou indiquer « non disponible ».
2. Analyser l’environnement externe selon **PESTEL** (Politique, Économique, Socioculturel, Technologique, Environnemental, Légal) en retenant uniquement les facteurs qui pèsent réellement sur le marché.
3. Évaluer les **cinq forces de Porter** (rivalité, nouveaux entrants, substituts, pouvoir des clients, pouvoir des fournisseurs) en qualifiant chaque intensité (faible, moyenne, forte ou indéterminée) et son effet concret.
4. Synthétiser les principaux chiffres-clés, menaces et opportunités macro, sans encore générer ni sélectionner d’opportunités détaillées.

## Livrable et critères de réussite

Sortie principale : `livrables/03-analyse-marche.md` (menaces, opportunités, chiffres-clés). [Gabarit](../../templates/03-analyse-marche.md).

L’analyse couvre les ordres de grandeur, PESTEL, Porter et une synthèse claire des menaces et opportunités, en signalant toute donnée manquante ou estimée.

## Arrêts et validation

Ne pas relancer une collecte générale pour remplir chaque case : indiquer « non disponible » lorsqu’une dimension manque et proposer à l’utilisateur soit un complément ciblé, soit de poursuivre avec ce périmètre partiel.

**Validation humaine.** Faire valider l’analyse du marché, les ordres de grandeur et les réserves avant l’étape 4, puis mettre à jour `projet.md`.

## Transmission

Transmettre à l’étape 4 l’analyse du marché validée (`livrables/03-analyse-marche.md`), ses chiffres-clés, ses menaces et ses moteurs d’évolution.
