# Lancement Astra — Prototype endomembranaire v1

## État actuel

Lire d'abord `../PROTOTYPE.md`. Le premier prototype 3D du Module 02 est construit. Le script `build_sem_prototype.py` lance désormais `build_module02_volume.py`. Les premiers schémas plats restent des variantes secondaires. Poursuivre à partir de la coupe 3D et préparer les transitions de bourgeonnement et de fusion.

## Précondition

Ouvrir Blender 5.1 ou plus récent avec une scène vide dans le dossier `projets/systeme-endomembranaire-v1/blender/`. Vérifier la connexion Blender MCP avant toute action.

## Contrôle local

Depuis la racine du dépôt, exécuter :

```text
python3 projets/systeme-endomembranaire-v1/scripts/check_prototype_setup.py
```

Le résultat attendu est `READY_FOR_ASTRA`.

## Prompt à donner à Astra

```text
Travaille uniquement dans le projet `projets/systeme-endomembranaire-v1/`. Lis en entier `AGENTS.md`, `docs/VISUAL_COMMUNICATION_STYLE.md`, `docs/SCIENTIFIC_VISUALIZATION_RULES.md`, `docs/REVIEW_CHECKLIST.md`, `docs/ASSET_LIBRARY_SPEC.md`, puis le brief `projets/systeme-endomembranaire-v1/systeme-endomembranaire-v1.md`. Lis aussi les storyboards des modules 02 et 03, le manifeste du prototype, les simplifications et l'architecture Blender du projet.

Crée d'abord une copie de travail ou un checkpoint. Utilise `scripts/build_sem_prototype.py` comme point de départ seulement ; remplace ses objets de démonstration par des composants paramétriques réutilisables. Ne modifie aucun document général du dépôt, le PDF du cours ni des fichiers hors du projet.

Construis uniquement le prototype des modules 02 « Équivalence topologique » et 03 « Cycle générique de transport vésiculaire ». Garde les composants séparés : membrane, vésicule, cargo soluble, protéine transmembranaire, manteau, composants de ciblage, marqueurs topologiques, flèches et labels. Utilise les noms et collections indiqués dans `blender/prototype-architecture.md`.

Avant d'animer, contrôle chaque image clé : le triangle cytosolique reste cytosolique ; le cercle et le cargo restent luminal, puis extracellulaires après exocytose. Les mouvements sont des ILLUSTRATION clairement identifiables, pas une simulation. Ne mets ni bloom, glow, particules, profondeur de champ, oscillation décorative, rotation de vésicule ni caméra mobile.

Produis d'abord une image fixe de validation pour chaque module. Ensuite, crée deux micro-animations de 20 à 30 secondes, avec une image d'arrêt lisible, et les variantes COURS, ED_QUESTION et ED_CORRECTION sans dupliquer la géométrie maître. Mets à jour le manifeste avec la version de Blender, les exports et les limites restantes. Laisse le statut DRAFT : une personne compétente doit effectuer les revues scientifique, pédagogique et visuelle avant VALIDATED.
```

## Livrables attendus d'Astra

- `blender/asset-library.blend` et des scènes liées si nécessaire ;
- composants paramétriques pour les trois assets prioritaires ;
- une image fixe de validation par module ;
- micro-animations, variantes COURS, ED_QUESTION et ED_CORRECTION ;
- manifeste mis à jour ;
- note des points qui demandent une validation humaine.
